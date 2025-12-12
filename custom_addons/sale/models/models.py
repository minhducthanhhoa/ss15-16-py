# 1.Model sale.order
# File: sale/models/sale_order.py
# Chức năng: Đại diện cho đơn bán hàng hoặc báo giá.
# Chứa các thông tin:
# Khách hàng
# Ngày đơn hàng
# Trạng thái (draft, sent, sale, cancel…)
# Tổng tiền, thuế, chiết khấu
# Các dòng sản phẩm (order line)
# Dòng code quan trọng nhất:
# class SaleOrder(models.Model):
#     _name = 'sale.order'
#     _description = 'Sales Order'
# Giải thích: Khai báo đây là model chính, quản lý dữ liệu đơn bán 
# hàng.

# 2.Model sale.order.line
# File: sale/models/sale_order.py
# Chức năng: Quản lý từng dòng sản phẩm trong đơn bán hàng.
# Chứa thông tin:
# Sản phẩm
# Số lượng
# Đơn giá
# Thuế
# Thành tiền
# Dòng code quan trọng nhất:
# class SaleOrderLine(models.Model):
#     _name = 'sale.order.line'
#     _description = 'Sales Order Line'
# Giải thích: Đây là bảng quan hệ one-to-many với sale.order.

# 3.Model res.partner (được mở rộng trong sale)
# File: sale/models/res_partner.py
# Chức năng: Kế thừa model liên hệ khách hàng để thêm các trường phục vụ bán
# hàng.
# Dòng code quan trọng nhất:
# class Partner(models.Model):
#     _inherit = 'res.partner'
# Giải thích: Mở rộng khách hàng với các thông tin về doanh số, điều khoản 
# thanh toán,…