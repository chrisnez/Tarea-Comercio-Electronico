# -*- coding: utf-8 -*-
# Modelo 4: food.order - Pedidos de la tienda de alimentos
# Gestiona los pedidos realizados por los clientes

from odoo import models, fields, api


class FoodOrder(models.Model):
    """
    Pedido de alimentos y bebidas.
    Registra cada pedido realizado por un cliente, incluyendo
    el detalle de productos, montos y estado del pedido.
    """
    _name = 'food.order'
    _description = 'Pedido de Alimentos'
    _order = 'date_order desc, id desc'
    _rec_name = 'name'

    # Número único de pedido (generado automáticamente)
    name = fields.Char(
        string='Pedido N°',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: self._generate_order_number()
    )
    
    # Cliente que realiza el pedido
    customer_id = fields.Many2one('res.partner', string='Cliente', required=True)
    
    # Nombre del cliente (búsqueda rápida)
    customer_name = fields.Char(related='customer_id.name', string='Nombre del Cliente')
    
    # Fecha del pedido
    date_order = fields.Datetime(
        string='Fecha del Pedido',
        default=fields.Datetime.now,
        required=True
    )
    
    # Fecha de entrega estimada
    delivery_date = fields.Date(string='Fecha de Entrega Estimada')
    
    # Estado del pedido (diagrama de estados)
    state = fields.Selection([
        ('draft', 'Borrador'),
        ('confirmed', 'Confirmado'),
        ('preparing', 'En Preparación'),
        ('shipped', 'Enviado'),
        ('delivered', 'Entregado'),
        ('cancelled', 'Cancelado'),
    ], string='Estado', default='draft', required=True)
    
    # Líneas del pedido (productos)
    order_line_ids = fields.One2many(
        'food.order.line',
        'order_id',
        string='Líneas del Pedido'
    )
    
    # Subtotal (suma de líneas sin impuestos)
    amount_subtotal = fields.Monetary(
        string='Subtotal',
        compute='_compute_amounts',
        store=True,
        currency_field='currency_id'
    )
    
    # Total del pedido (con impuestos)
    amount_total = fields.Monetary(
        string='Total',
        compute='_compute_amounts',
        store=True,
        currency_field='currency_id'
    )
    
    # Moneda
    currency_id = fields.Many2one(
        'res.currency',
        string='Moneda',
        default=lambda self: self._get_default_currency()
    )
    
    # Notas del pedido
    notes = fields.Text(string='Notas')
    
    # Dirección de entrega
    delivery_address = fields.Text(string='Dirección de Entrega')
    
    # Método de pago
    payment_method = fields.Selection([
        ('cash', 'Efectivo'),
        ('transfer', 'Transferencia Bancaria'),
        ('card', 'Tarjeta de Crédito/Débito'),
        ('mercado_pago', 'Mercado Pago'),
    ], string='Método de Pago', default='cash')
    
    # Número de productos en el pedido
    product_count = fields.Integer(
        string='Cant. Productos',
        compute='_compute_product_count',
        store=True
    )

    def _generate_order_number(self):
        """
        Genera un número de pedido único con el formato:
        PED-{año}-{número secuencial}
        """
        seq = self.env['ir.sequence'].next_by_code('food.order') or '/'
        return f'PED-{seq}'

    def _get_default_currency(self):
        """
        Obtiene la moneda por defecto de la compañía.
        """
        return self.env.company.currency_id

    @api.depends('order_line_ids', 'order_line_ids.subtotal')
    def _compute_amounts(self):
        """
        Calcula el subtotal y total del pedido.
        El subtotal es la suma de todas las líneas.
        El total incluye impuestos (10% para este ejemplo).
        """
        for order in self:
            subtotal = sum(line.subtotal for line in order.order_line_ids)
            order.amount_subtotal = subtotal
            # Aplicamos 10% de impuesto (IVA general)
            order.amount_total = subtotal * 1.10

    @api.depends('order_line_ids')
    def _compute_product_count(self):
        """
        Calcula cuántos productos diferentes hay en el pedido.
        """
        for order in self:
            order.product_count = len(order.order_line_ids)

    def action_confirm(self):
        """Confirma el pedido (cambia estado a 'Confirmado')"""
        self.state = 'confirmed'

    def action_prepare(self):
        """Pone el pedido en preparación"""
        self.state = 'preparing'

    def action_ship(self):
        """Marca el pedido como enviado"""
        self.state = 'shipped'

    def action_deliver(self):
        """Marca el pedido como entregado"""
        self.state = 'delivered'

    def action_cancel(self):
        """Cancela el pedido"""
        self.state = 'cancelled'
