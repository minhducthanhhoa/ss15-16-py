# -*- coding: utf-8 -*-
# from odoo import http


# class StudentsManager(http.Controller):
#     @http.route('/students_manager/students_manager', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/students_manager/students_manager/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('students_manager.listing', {
#             'root': '/students_manager/students_manager',
#             'objects': http.request.env['students_manager.students_manager'].search([]),
#         })

#     @http.route('/students_manager/students_manager/objects/<model("students_manager.students_manager"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('students_manager.object', {
#             'object': obj
#         })

