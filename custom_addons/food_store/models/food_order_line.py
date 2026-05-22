# -*- coding: utf-8 -*-
# Modelo 5: food.order.line - Líneas del pedido
# Cada línea representa un producto y su cantidad dentro de un pedido

from odoo import models, fields, api


class FoodOrderLine(models.Model):
    """
    Línea de detalle del pedido.
    Cada línea contiene un producto, la cantidad solicitada,
    el precio unitario y calcula el subtotal automáticamente.
    """
    _name = 'food.order.line'
    _description = 'Línea de Pedido'
    _order = 'id asc'

    # Pedido al que pertenece esta línea
    order_id = fields.Many2one(
        'food.order',
        string='Pedido',
        required=True,
        ondelete='cascade'
    )
    
    # Producto solicitado
    product_id = fields.Many2one(
        'product.template',
        string='Producto',
        required=True,
        domain=[('food_category_id', '!=', False)]
    )
    
    # Nombre del producto (para referencia visual)
    product_name = fields.Char(related='product_id.name', string='Nombre del Producto')
    
    # Cantidad solicitada
    quantity = fields.Float(
        string='Cantidad',
        required=True,
        default=1.0,
        digits='Product Unit of Measure'
    )
    
    # Unidad de medida (kg, unidades, litros, etc.)
    uom_id = fields.Many2one(
        'uom.uom',
        string='Unidad de Medida',
        related='product_id.uom_id'
    )
    
    # Precio unitario del producto
    price_unit = fields.Float(
        string='Precio Unitario',
        required=True,
        digits='Product Price'
    )
    
    # Descuento aplicado (%)
    discount = fields.Float(
        string='Descuento (%)',
        default=0.0,
        digits='Discount'
    )
    
    # Subtotal de la línea (cantidad * precio_unitario - descuento)
    subtotal = fields.Monetary(
        string='Subtotal',
        compute='_compute_subtotal',
        store=True,
        currency_field='currency_id'
    )
    
    # Moneda (relacionada con el pedido)
    currency_id = fields.Many2one(related='order_id.currency_id', string='Moneda')

    @api.depends('quantity', 'price_unit', 'discount')
    def _compute_subtotal(self):
        """
        Calcula el subtotal de la línea:
        subtotal = cantidad × precio_unitario × (1 - descuento/100)
        """
        for line in self:
            subtotal = line.quantity * line.price_unit
            if line.discount > 0:
                subtotal = subtotal * (1 - line.discount / 100.0)
            line.subtotal = subtotal

    @api.onchange('product_id')
    def _onchange_product_id(self):
        """
        Cuando se selecciona un producto, auto-completa el precio unitario
        con el precio de venta del producto.
        """
        if self.product_id:
            self.price_unit = self.product_id.list_price
