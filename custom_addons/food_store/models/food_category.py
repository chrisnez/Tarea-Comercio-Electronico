# -*- coding: utf-8 -*-
# Modelo 1: food.category - Categorías de alimentos y bebidas
# Permite organizar los productos en categorías como Bebidas, Lácteos, Carnes, etc.

from odoo import models, fields, api


class FoodCategory(models.Model):
    """
    Categoría de alimentos y bebidas.
    Cada categoría agrupa productos similares para facilitar la navegación
    en la tienda online.
    """
    _name = 'food.category'
    _description = 'Categoría de Alimentos'
    _order = 'name asc'

    # Nombre de la categoría (ej: Bebidas, Lácteos, Panadería)
    name = fields.Char(string='Nombre', required=True, translate=True)
    
    # Descripción detallada de la categoría
    description = fields.Text(string='Descripción', translate=True)
    
    # Categoría padre para jerarquías (ej: Bebidas -> Gaseosas, Jugos)
    parent_id = fields.Many2one('food.category', string='Categoría Padre')
    
    # Subcategorías (relación inversa)
    child_ids = fields.One2many('food.category', 'parent_id', string='Subcategorías')
    
    # Productos que pertenecen a esta categoría
    product_ids = fields.One2many('product.template', 'food_category_id', string='Productos')
    
    # Cantidad de productos en esta categoría (campo calculado)
    product_count = fields.Integer(
        string='Cant. Productos',
        compute='_compute_product_count',
        store=True
    )
    
    # Imagen representativa de la categoría
    image = fields.Binary(string='Imagen', attachment=True)
    
    # Activo/inactivo para ocultar categorías sin borrarlas
    active = fields.Boolean(string='Activo', default=True)

    @api.depends('product_ids')
    def _compute_product_count(self):
        """
        Calcula automáticamente cuántos productos tiene cada categoría.
        Esto permite mostrar el conteo en las vistas de forma dinámica.
        """
        for category in self:
            category.product_count = len(category.product_ids)
