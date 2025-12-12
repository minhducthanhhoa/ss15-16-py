# -*- coding: utf-8 -*-
# from odoo import http


# class RevenueManagement(http.Controller):
#     @http.route('/revenue_management/revenue_management', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/revenue_management/revenue_management/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('revenue_management.listing', {
#             'root': '/revenue_management/revenue_management',
#             'objects': http.request.env['revenue_management.revenue_management'].search([]),
#         })

#     @http.route('/revenue_management/revenue_management/objects/<model("revenue_management.revenue_management"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('revenue_management.object', {
#             'object': obj
#         })

