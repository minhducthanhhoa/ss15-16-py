# -*- coding: utf-8 -*-
# from odoo import http


# class Hello-student(http.Controller):
#     @http.route('/hello-student/hello-student', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/hello-student/hello-student/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('hello-student.listing', {
#             'root': '/hello-student/hello-student',
#             'objects': http.request.env['hello-student.hello-student'].search([]),
#         })

#     @http.route('/hello-student/hello-student/objects/<model("hello-student.hello-student"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('hello-student.object', {
#             'object': obj
#         })

