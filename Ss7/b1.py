
# --- DỮ LIỆU THÔ BAN ĐẦU ---
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email        = "  Student01@GMAIL.COM  "

# --- CHUẨN HÓA: gán lại kết quả vào chính biến đó ---

# Họ tên: xóa khoảng trắng + viết hoa chữ cái đầu mỗi từ
student_name = student_name.strip().title()

# Mã học viên: xóa khoảng trắng + viết hoa toàn bộ
student_code = student_code.strip().upper()

# Email: xóa khoảng trắng + viết thường toàn bộ
email = email.strip().lower()

# --- IN KẾT QUẢ ---
print("Ho ten: " + student_name)
print("Ma hoc vien: " + student_code)
print("Email: " + email)