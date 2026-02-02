# -*- coding: utf-8 -*-
# from odoo import http


# class TxMisTemplatesAndImprovements(http.Controller):
#     @http.route('/tx_mis_templates_and_improvements/tx_mis_templates_and_improvements', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/tx_mis_templates_and_improvements/tx_mis_templates_and_improvements/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('tx_mis_templates_and_improvements.listing', {
#             'root': '/tx_mis_templates_and_improvements/tx_mis_templates_and_improvements',
#             'objects': http.request.env['tx_mis_templates_and_improvements.tx_mis_templates_and_improvements'].search([]),
#         })

#     @http.route('/tx_mis_templates_and_improvements/tx_mis_templates_and_improvements/objects/<model("tx_mis_templates_and_improvements.tx_mis_templates_and_improvements"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('tx_mis_templates_and_improvements.object', {
#             'object': obj
#         })

