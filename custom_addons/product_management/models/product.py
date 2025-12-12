from odoo import models, fields


class Product(models.Model):
    _name = 'product.management'
    _description = 'Quản lý Sản phẩm'

    product_name = fields.Char(
        string='Tên sản phẩm',
        required=True
    )

    product_price = fields.Float(
        string='Giá sản phẩm',
        required=True,
        default=0.0
    )

    product_quantity = fields.Integer(
        string='Số lượng',
        required=True,
        default=0
    )
