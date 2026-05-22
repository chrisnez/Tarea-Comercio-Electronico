# -*- coding: utf-8 -*-
# Modelo 2: food.supplier - Proveedores de alimentos
# Almacena la información de los proveedores que abastecen los productos

from odoo import models, fields, api


class FoodSupplier(models.Model):
    """
    Proveedor de alimentos y bebidas.
    Registra los datos de contacto y las condiciones comerciales
    de cada proveedor que abastece la tienda.
    """
    _name = 'food.supplier'
    _description = 'Proveedor de Alimentos'
    _rec_name = 'name'
    _order = 'name asc'

    # Nombre comercial del proveedor
    name = fields.Char(string='Nombre', required=True)
    
    # Persona de contacto en el proveedor
    contact_person = fields.Char(string='Persona de Contacto')
    
    # Teléfono principal
    phone = fields.Char(string='Teléfono')
    
    # Correo electrónico
    email = fields.Char(string='Correo Electrónico')
    
    # Sitio web del proveedor
    website = fields.Char(string='Sitio Web')
    
    # Dirección física del proveedor
    street = fields.Char(string='Dirección')
    city = fields.Char(string='Ciudad')
    state = fields.Char(string='Provincia/Estado')
    country = fields.Char(string='País')
    
    # Productos que nos provee (relación con product.template)
    product_ids = fields.One2many('product.template', 'supplier_id', string='Productos')
    
    # Cantidad de productos que nos provee (campo calculado)
    product_count = fields.Integer(
        string='Cant. Productos',
        compute='_compute_product_count',
        store=True
    )
    
    # Notas internas sobre el proveedor
    notes = fields.Text(string='Notas')
    
    # Estado del proveedor
    active = fields.Boolean(string='Activo', default=True)

    @api.depends('product_ids')
    def _compute_product_count(self):
        """
        Calcula cuántos productos nos provee cada proveedor.
        """
        for supplier in self:
            supplier.product_count = len(supplier.product_ids)
