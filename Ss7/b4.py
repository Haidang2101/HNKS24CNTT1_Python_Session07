
# --- NHẬP SỐ LƯỢNG PHIẾU ---
so_phieu = int(input("Nhap so luong phieu dang ky can xu ly: "))

# Bẫy 1: Số lượng phiếu không hợp lệ
if so_phieu <= 0:
    print("So luong phieu dang ky khong hop le.")
else:
    # --- VÒNG LẶP XỬ LÝ TỪNG PHIẾU ---
    for phieu in range(1, so_phieu + 1):
        print("\n--- Phieu dang ky so " + str(phieu) + " ---")
        chuoi_dang_ky = input("Nhap thong tin dang ky (Ho ten | Khoa hoc | Ma HV | Email): ")

        # Bẫy 2: Tách chuỗi, kiểm tra đủ 4 phần
        # Kỹ thuật: split("|") tách theo dấu phân cách
        parts = chuoi_dang_ky.split("|")

        if len(parts) < 4:
            print("Du lieu dang ky khong hop le. Bo qua phieu nay.")
            continue

        # --- CHUẨN HÓA TỪNG TRƯỜNG ---
        # strip() xóa khoảng trắng, title() viết hoa đầu từ
        ho_ten   = parts[0].strip().title()

        # strip() xóa khoảng trắng, title() chuẩn hóa tên khóa
        ten_khoa = parts[1].strip().title()

        # strip() xóa khoảng trắng, upper() viết hoa toàn bộ
        ma_hv    = parts[2].strip().upper()

        # strip() xóa khoảng trắng, lower() viết thường toàn bộ
        email    = parts[3].strip().lower()

        # Bẫy 3: Kiểm tra email có chứa "@"
        # Kỹ thuật: dùng "in" để kiểm tra ký tự trong chuỗi
        if "@" not in email:
            print("Email khong hop le. Bo qua phieu nay.")
            continue

        # Bẫy 4: Kiểm tra độ dài mã học viên
        # Kỹ thuật: len() đếm số ký tự
        if len(ma_hv) < 5:
            print("Ma hoc vien khong hop le. Bo qua phieu nay.")
            continue

        # --- TẠO MÃ XÁC NHẬN ---
        # Kỹ thuật: upper() viết hoa + replace(" ", "-") thay khoảng trắng bằng "-"
        ten_khoa_ma = ten_khoa.upper().replace(" ", "-")
        ma_xac_nhan = ma_hv + "_" + ten_khoa_ma

        # --- IN PHIẾU ĐÃ CHUẨN HÓA ---
        print("===== PHIEU DANG KY DA CHUAN HOA =====")
        print("Hoc vien  : " + ho_ten)
        print("Khoa hoc  : " + ten_khoa)
        print("Ma hoc vien: " + ma_hv)
        print("Email     : " + email)
        print("Ma xac nhan: " + ma_xac_nhan)
        print("=======================================")