from odoo import models, fields
from datetime import date


class Employee(models.Model):
    _name = "hr.employee.custom"
    _description = "Employee Management"

    name = fields.Char(string="Employee Name", required=True)

    position = fields.Selection(
        selection=[
            ('manager', 'Manager'),
            ('developer', 'Developer'),
            ('hr', 'Human Resources'),
        ],
        string="Position",
        required=True,
        default='developer'
    )

    salary = fields.Float(
        string="Salary",
        default=1000    # giá trị mặc định theo yêu cầu
    )

    start_date = fields.Date(
        string="Start Date",
        default=fields.Date.today     # tự động lấy ngày hôm nay
    )
