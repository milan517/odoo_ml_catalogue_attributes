{
    'name': 'Catalogue Attribute Extension',
    'version': '19.0.1.0.0',
    'category': 'Website',
    'summary': 'Control attribute visibility in the product catalogue',
    'author': 'Djema Consulting',
    'website': '',
    'depends': [
        'product',
        'website_sale',
    ],
    'data': [
        'views/product_attribute_views.xml',
        'views/product_attribute_catalogue.xml',
    ],
    'price': 75.00,
    'currency': 'EUR',
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}