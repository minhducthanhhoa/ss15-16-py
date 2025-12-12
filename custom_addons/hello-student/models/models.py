# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class hello-student(models.Model):
#     _name = 'hello-student.hello-student'
#     _description = 'hello-student.hello-student'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

