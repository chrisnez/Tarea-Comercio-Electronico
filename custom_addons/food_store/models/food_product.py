# -*- coding: utf-8 -*-
# Modelo 3: Extensión de product.template - Campos específicos para alimentos
# Extiende el modelo de producto de Odoo con campos específicos para alimentos y bebidas

from odoo import models, fields, api


class ProductTemplate(models.Model):
    """
    Extensión del modelo product.template (producto estándar de Odoo).
    Agrega campos específicos para alimentos y bebidas como información
    nutricional, origen y fechas de vencimiento.
    """
    _inherit = 'product.template'

    # Relación con la categoría de alimentos (custom)
    food_category_id = fields.Many2one(
        'food.category',
        string='Categoría de Alimento',
        help='Categoría personalizada para clasificar alimentos y bebidas'
    )
    
    # Relación con el proveedor
    supplier_id = fields.Many2one(
        'food.supplier',
        string='Proveedor',
        help='Proveedor que abastece este producto'
    )
    
    # Información nutricional (texto libre para describir valores nutricionales)
    nutritional_info = fields.Text(
        string='Información Nutricional',
        help='Valores nutricionales del producto'
    )
    
    # Días de vencimiento desde la producción
    expiration_days = fields.Integer(
        string='Días de Vencimiento',
        help='Cantidad de días desde producción hasta vencimiento',
        default=30
    )
    
    # Fecha de vencimiento (calculada desde la producción)
    expiration_date = fields.Date(
        string='Fecha de Vencimiento',
        help='Fecha límite de consumo del producto',
        compute='_compute_expiration_date',
        store=True
    )
    
    # País de origen del producto
    origin_country = fields.Char(
        string='País de Origen',
        help='País donde se produjo o cultivó el alimento'
    )
    
    # Indica si el producto es perecedero (necesita refrigeración)
    is_perishable = fields.Boolean(
        string='Es Perecedero',
        help='Requiere refrigeración o tiene vida útil limitada',
        default=False
    )
    
    # Temperatura de conservación recomendada
    storage_temp = fields.Char(
        string='Temperatura de Conservación',
        help='Ej: 0-4°C, -18°C, Ambiente'
    )
    
    # Ingredientes del producto
    ingredients = fields.Text(
        string='Ingredientes',
        help='Lista de ingredientes del producto'
    )
    
    # Alérgenos (texto para listar alérgenos presentes)
    allergens = fields.Text(
        string='Alérgenos',
        help='Contiene: gluten, lácteos, frutos secos, etc.'
    )
    
    # Certificaciones del producto (orgánico, libre de gluten, etc.)
    certifications = fields.Char(
        string='Certificaciones',
        help='Ej: Orgánico, Sin TACC, Kosher, etc.'
    )

    @api.depends('create_date', 'expiration_days')
    def _compute_expiration_date(self):
        """
        Calcula la fecha de vencimiento basada en la fecha de creación
        del producto más los días de vencimiento configurados.
        """
        for product in self:
            if product.create_date and product.expiration_days:
                # Sumamos los días de vencimiento a la fecha de creación
                create_date = product.create_date.date()
                product.expiration_date = fields.Date.add(
                    create_date, days=product.expiration_days
                )
            else:
                product.expiration_date = False
