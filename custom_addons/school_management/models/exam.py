from odoo import models, fields


class Exam(models.Model):
    _name = "exam.management"
    _description = "Exam Information"

    exam_date = fields.Date(string="Exam Date")
    subject = fields.Char(string="Subject")

    school_id = fields.Many2one("school.management", string="School")

    students = fields.Many2many("student.management", string="Students")
