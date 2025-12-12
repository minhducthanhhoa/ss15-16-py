# 1.Tầng nào?
# → Đây là Controller, tầng xử lý request/response giữa người dùng và hệ thống.

# 2.Chức năng file?

# Controller trong CRM dùng để:
# Tạo API endpoint phục vụ trang web CRM
# Nhận request từ người dùng (web)
# Render template website CRM
# Truy xuất model → trả dữ liệu dạng HTML

# 3.Dòng code quan trọng nhất:
# @http.route(['/crm'], type='http', auth="public", website=True)
# def crm_page(self, **kw):

# Giải thích:
# Định nghĩa một HTTP route tại URL /crm
# auth="public" → ai cũng truy cập được
# website=True → route dùng cho website, không phải backend
# Khi người dùng truy cập trang web /crm → Odoo chạy hàm này