from odoo import models, fields, api


class Student(models.Model):
    _name = "student.management"
    _description = "Student Information"

    name = fields.Char(string="Student Name", required=True)
    age = fields.Integer(string="Age")
    score = fields.Float(string="Score")

    school_id = fields.Many2one("school.management", string="School")

    exam_ids = fields.Many2many("exam.management", string="Exams")

    @api.model
    def create_student(self, vals):
        return self.create(vals)

    def update_student(self, vals):
        return self.write(vals)

    def calculate_average_score(self):
        if not self.exam_ids:
            return 0
        scores = self.exam_ids.mapped("score")  
        return sum(scores) / len(scores)
