# -*- coding: utf-8 -*-
{
    'name': 'Food Store - Tienda de Alimentos y Bebidas',
    'version': '1.1',
    'summary': 'Módulo personalizado para tienda de alimentos y bebidas',
    'description': """
        Módulo de comercio electrónico para tienda de alimentos y bebidas.
        Proyecto Final - Comercio Electrónico
        
        Modelos incluidos:
        - food.category: Categorías de alimentos
        - food.supplier: Proveedores
        - product.template: Extensión con campos específicos de alimentos
        - food.order: Pedidos
        - food.order.line: Líneas de pedido
        - food.review: Reseñas de productos
    """,
    'author': 'Estudiante - Comercio Electrónico',
    'category': 'Sales/E-commerce',
    'depends': [
        'base',
        'sale',
        'product',
        'website_sale',
        'stock',
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/demo_data.xml',
        'views/food_category_views.xml',
        'views/food_supplier_views.xml',
        'views/food_product_views.xml',
        'views/food_order_views.xml',
        'views/food_review_views.xml',
        'views/shop_views.xml',
        'views/homepage_views.xml',
        'views/menu_views.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
