from odoo import models, fields


class Employee(models.Model):
    _name = 'hr.employee.management'
    _description = 'Quản lý Nhân viên'

    employee_name = fields.Char(
        string='Tên nhân viên',
        required=True
    )

    employee_status = fields.Selection(
        selection=[
            ('active', 'Đang làm việc'),
            ('inactive', 'Ngừng làm'),
        ],
        string='Trạng thái',
        required=True,
        default='active'
    )
