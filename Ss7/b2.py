# ============================================================
# HỆ THỐNG XỬ LÝ GIAO DỊCH HỌC PHÍ — Rikkei Education
# ============================================================

transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# SỬA 1: Gán lại kết quả strip() vào chính biến transaction
# Lỗi cũ: transaction.strip() — gọi nhưng không lưu kết quả
transaction = transaction.strip()

# SỬA 2: Dùng đúng delimiter "|" thay vì "-"
# Lỗi cũ: transaction.split("-") — cắt nhầm vào mã khóa học PYTHON-01
parts = transaction.split("|")

# SỬA 3: Thêm .strip() cho từng phần sau khi split để xóa khoảng trắng thừa
# Lỗi cũ: parts[0].title() trực tiếp mà không strip — kết quả còn dấu cách
student_name = parts[0].strip().title()
course_code  = parts[1].strip()
status       = parts[3].strip().upper()

# SỬA 4: Chuyển amount từ chuỗi sang int trước khi định dạng số có dấu phẩy
# Lỗi cũ: parts[2] là chuỗi, không thể dùng {:,} trực tiếp trên str
amount = int(parts[2].strip())

# --- IN KẾT QUẢ ---
print("Hoc vien : " + student_name)
print("Khoa hoc : " + course_code)
print("So tien  : " + str(amount) + " VND")
print("Trang thai: " + status)