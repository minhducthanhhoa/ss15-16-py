# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class students_manager(models.Model):
#     _name = 'students_manager.students_manager'
#     _description = 'students_manager.students_manager'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

