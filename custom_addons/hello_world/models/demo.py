from odoo import models, fields


class DemoModel(models.Model):
    _name = 'demo.hello'
    _description = 'Cơ sở dữ liệu dành cho việc demo'

    name = fields.Char(string='Trên', required=True)
    description = fields.Text(string='Mô tả')