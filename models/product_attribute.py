from odoo import models, fields

class ProductAttribute(models.Model):
    _inherit = 'product.attribute'

    in_catalogue = fields.Boolean(
        string='Show in Catalogue', 
        default=False,
        help="If checked, this attribute will be visible in the catalogue."
    )

    show_attribute_name = fields.Boolean(
        string='Show attribute name',
        default=True,
        help='If checked, the attribute name will be visible in the catalogue.'
    )