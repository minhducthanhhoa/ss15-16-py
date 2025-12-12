from odoo import models, fields, api


class Revenue(models.Model):
    _name = "revenue.record"
    _description = "Revenue Record"

    date = fields.Date(string="Date", required=True)
    amount = fields.Float(string="Amount", required=True, default=0.0)
    description = fields.Text(string="Description")

    @api.model
    def total_revenue(self, start_date, end_date):
        records = self.search([
            ("date", ">=", start_date),
            ("date", "<=", end_date),
        ])

        total = sum(records.mapped("amount"))
        return total
