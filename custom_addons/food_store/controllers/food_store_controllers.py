# -*- coding: utf-8 -*-
# Controladores para la tienda de alimentos y bebidas
# Extiende website_sale para agregar funcionalidad de reseñas

from odoo import http
from odoo.http import request
from odoo.addons.website_sale.controllers.main import WebsiteSale
from odoo.addons.http_routing.models.ir_http import slugify


class FoodStoreHomepage(http.Controller):
    """
    Controlador para la homepage personalizada de ChrisnezShop.
    """

    @http.route('/chrisnez-home', type='http', auth='public', website=True)
    def chrisnez_homepage(self, **kwargs):
        """
        Renderiza la homepage personalizada con productos destacados,
        categorias y resenas.
        """
        env = request.env

        # Productos publicados en la web
        Product = env['product.template']
        featured = Product.sudo().search([
            ('sale_ok', '=', True),
            ('website_published', '=', True),
        ], limit=8, order='website_sequence ASC, id DESC')

        # Categorias publicas
        Category = env['product.public.category']
        categories = Category.sudo().search([], order='name ASC')

        # Resenas aprobadas
        Review = env['food.review']
        reviews = Review.sudo().search([
            ('is_approved', '=', True),
        ], limit=6, order='id DESC')

        values = {
            'featured_products': featured,
            'categories': categories,
            'reviews': reviews,
            'slugify': slugify,
        }
        return request.render('food_store.chrisnez_homepage', values)


class FoodStoreWebsiteSale(WebsiteSale):
    """
    Controlador que extiende WebsiteSale para integrar las funcionalidades
    específicas del módulo food_store (reseñas, categorías de alimentos, etc.).
    """

    def _get_food_reviews(self, product_template_id, approved_only=True):
        """
        Obtiene las reseñas de un producto.
        
        :param product_template_id: ID del product.template
        :param approved_only: Si es True, solo devuelve reseñas aprobadas
        :return: recordset de food.review
        """
        domain = [('product_id', '=', product_template_id)]
        if approved_only:
            domain.append(('is_approved', '=', True))
        return request.env['food.review'].sudo().search(domain)

    def _get_average_rating(self, product_template_id):
        """
        Calcula el promedio de puntuación de un producto.
        
        :param product_template_id: ID del product.template
        :return: float con el promedio (0.0 si no hay reseñas)
        """
        reviews = self._get_food_reviews(product_template_id)
        if not reviews:
            return 0.0
        total = sum(review.rating_value for review in reviews)
        return round(total / len(reviews), 1)

    def _get_review_stats(self, product_template_id):
        """
        Obtiene estadísticas completas de reseñas para un producto.
        
        :param product_template_id: ID del product.template
        :return: dict con total, promedio, y conteo por puntuación
        """
        reviews = self._get_food_reviews(product_template_id)
        stats = {
            'total_reviews': 0,
            'average_rating': 0.0,
            'rating_counts': {1: 0, 2: 0, 3: 0, 4: 0, 5: 0},
            'recommendation_pct': 0.0,
        }
        if not reviews:
            return stats

        stats['total_reviews'] = len(reviews)
        total_rating = 0
        recommended = 0

        for review in reviews:
            rating_val = int(review.rating)
            total_rating += rating_val
            if review.would_recommend:
                recommended += 1
            if rating_val in stats['rating_counts']:
                stats['rating_counts'][rating_val] += 1

        stats['average_rating'] = round(total_rating / len(reviews), 1)
        stats['recommendation_pct'] = round(
            (recommended / len(reviews)) * 100, 1
        )
        return stats

    @http.route()
    def product(self, product, category=None, search='', **kwargs):
        """
        Extiende la vista de producto de website_sale para agregar
        la información de reseñas al contexto de la plantilla.
        """
        # Obtener reseñas y estadísticas del producto
        reviews = self._get_food_reviews(product.id)
        review_stats = self._get_review_stats(product.id)

        # Preparar datos adicionales para el template
        values = {
            'food_reviews': reviews,
            'food_review_stats': review_stats,
            'food_category': product.food_category_id,
            'nutritional_info': product.nutritional_info,
            'ingredients': product.ingredients,
            'allergens': product.allergens,
            'storage_temp': product.storage_temp,
            'is_perishable': product.is_perishable,
            'origin_country': product.origin_country,
            'certifications': product.certifications,
            'expiration_days': product.expiration_days,
            'expiration_date': product.expiration_date,
        }

        # Llamar al método padre y extender el contexto
        response = super(FoodStoreWebsiteSale, self).product(
            product, category=category, search=search, **kwargs
        )
        if hasattr(response, 'qcontext'):
            response.qcontext.update(values)
        return response

    @http.route('/food_store/submit_review', type='json', auth='public', methods=['POST'])
    def submit_review(self, product_id, rating, title, comment, would_recommend=True):
        """
        Endpoint JSON para enviar una reseña desde la tienda online.
        
        :param product_id: ID del producto
        :param rating: Puntuación (1-5 como string)
        :param title: Título de la reseña
        :param comment: Comentario detallado
        :param would_recommend: Si recomienda el producto
        :return: dict con estado de la operación
        """
        try:
            # Verificar que el usuario esté autenticado
            if request.env.user._is_public():
                return {
                    'success': False,
                    'error': 'Debe iniciar sesión para enviar una reseña.',
                }

            # Validar que el producto exista
            product = request.env['product.template'].sudo().browse(int(product_id))
            if not product.exists():
                return {
                    'success': False,
                    'error': 'El producto no existe.',
                }

            # Crear la reseña (pendiente de aprobación)
            review = request.env['food.review'].sudo().create({
                'product_id': int(product_id),
                'customer_id': request.env.user.partner_id.id,
                'rating': str(rating),
                'title': title,
                'comment': comment,
                'would_recommend': bool(would_recommend),
                'is_approved': False,  # Requiere moderación
            })

            return {
                'success': True,
                'review_id': review.id,
                'message': 'Reseña enviada correctamente. Estará visible una vez aprobada.',
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'Error al enviar la reseña: {str(e)}',
            }

    @http.route('/food_store/categories', type='json', auth='public', methods=['GET'])
    def get_categories(self):
        """
        Endpoint JSON que devuelve las categorías de alimentos activas.
        Útil para filtros dinámicos en la tienda online.
        """
        categories = request.env['food.category'].sudo().search(
            [('active', '=', True)]
        )
        return [
            {
                'id': cat.id,
                'name': cat.name,
                'product_count': cat.product_count,
            }
            for cat in categories
        ]
