from odoo import models, fields


class StudentScore(models.Model):
    _inherit = 'student.management'

    score_math = fields.Float(string="Math Score")
    score_english = fields.Float(string="English Score")

    score_average = fields.Float(
        string="Average Score",
        compute="compute_average",
        store=True
    )

    def compute_average(self):
        for rec in self:
            rec.score_average = (rec.score_math + rec.score_english) / 2 if 
            (rec.score_math or rec.score_english) else 0

    # Button function
    def action_calculate_average(self):
        for rec in self:
            rec.score_average = (rec.score_math + rec.score_english) / 2 if (rec.score_math or rec.score_english) else 0
