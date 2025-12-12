from odoo import models, fields


class Book(models.Model):
    _name = 'bookstore.book'
    _description = 'Thông tin Sách'

    title = fields.Char(string='Tên sách', required=True)
    author = fields.Char(string='Tác giả', required=True)
    price = fields.Float(string='Giá sách', required=True)
    publish_date = fields.Date(string='Ngày xuất bản')
