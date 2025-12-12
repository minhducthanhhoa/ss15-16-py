# 1.Tầng nào?

# → Đây là tầng MODEL trong kiến trúc 3 tầng MVC của Odoo.
# Nó chịu trách nhiệm xử lý dữ liệu – logic nghiệp vụ – ORM.

# 2.Chức năng file?
# File này định nghĩa model khách hàng tiềm năng (Lead/Opportunity) trong CRM.
# Bao gồm:

# Khai báo bảng dữ liệu (crm.lead)
# Khai báo field (name, email, phone…)
# Logic chuyển trạng thái: lead → opportunity
# Tính toán doanh thu dự kiến
# Validate dữ liệu

# 3.Dòng code quan trọng nhất:
# class Lead(models.Model):
#     _name = "crm.lead"
#     _description = "Lead/Opportunity"
# Giải thích:
# Tạo ra một Model Odoo mới mang tên "crm.lead"
# Odoo sinh ra bảng tương ứng crm_lead trong PostgreSQL
# Đây là trái tim của module CRM: toàn bộ thông tin khách hàng tiềm năng đều 
# lưu tại đây.

