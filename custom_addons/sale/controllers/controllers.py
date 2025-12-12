# 1.Controller hiển thị đơn hàng trên portal
# @http.route(['/my/orders'], type='http', auth="user", website=True)
# def portal_my_orders(self, **kw):
# Chức năng:
# Cho phép khách hàng đăng nhập portal xem danh sách đơn hàng của họ.

# 2.Chi tiết đơn hàng
# @http.route(['/my/orders/<int:order_id>'], type='http', auth="user", 
# website=True)
# def portal_order_page(self, order_id=None, **kw):
# Chức năng:
# Hiển thị thông tin chi tiết của 1 đơn hàng trên website.