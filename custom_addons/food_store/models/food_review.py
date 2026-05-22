# -*- coding: utf-8 -*-
# Modelo 6: food.review - Reseñas de productos
# Permite a los clientes calificar y comentar los productos que compraron

from odoo import models, fields, api


class FoodReview(models.Model):
    """
    Reseña de producto alimenticio.
    Los clientes pueden calificar los productos del 1 al 5 y dejar
    comentarios sobre su experiencia. Esto ayuda a otros compradores
    a tomar decisiones informadas.
    """
    _name = 'food.review'
    _description = 'Reseña de Producto'
    _order = 'create_date desc'
    _rec_name = 'product_id'

    # Producto reseñado
    product_id = fields.Many2one(
        'product.template',
        string='Producto',
        required=True
    )
    
    # Cliente que hizo la reseña
    customer_id = fields.Many2one(
        'res.partner',
        string='Cliente',
        required=True
    )
    
    # Nombre del cliente (para mostrar)
    customer_name = fields.Char(related='customer_id.name', string='Nombre del Cliente')
    
    # Puntuación del 1 al 5
    rating = fields.Selection([
        ('1', '1 - Muy Malo'),
        ('2', '2 - Malo'),
        ('3', '3 - Regular'),
        ('4', '4 - Bueno'),
        ('5', '5 - Excelente'),
    ], string='Puntuación', required=True, default='5')
    
    # Valor numérico de la puntuación (para cálculos)
    rating_value = fields.Float(
        string='Valor',
        compute='_compute_rating_value',
        store=True
    )
    
    # Título de la reseña
    title = fields.Char(string='Título', required=True)
    
    # Comentario detallado
    comment = fields.Text(string='Comentario')
    
    # Recomendaría este producto?
    would_recommend = fields.Boolean(
        string='Lo Recomienda',
        default=True
    )
    
    # Fecha de la reseña
    review_date = fields.Datetime(
        string='Fecha de Reseña',
        default=fields.Datetime.now
    )
    
    # Moderación: aprobado por el administrador
    is_approved = fields.Boolean(
        string='Aprobado',
        default=False,
        help='La reseña ha sido aprobada para mostrarse públicamente'
    )

    @api.depends('rating')
    def _compute_rating_value(self):
        """
        Convierte la selección de rating (string) a valor numérico.
        """
        rating_map = {'1': 1.0, '2': 2.0, '3': 3.0, '4': 4.0, '5': 5.0}
        for review in self:
            review.rating_value = rating_map.get(review.rating, 0.0)
