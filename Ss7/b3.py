# ============================================================
# HỆ THỐNG QUẢN LÝ NHÂN SỰ — Rikkei Education
# ============================================================

# --- DỮ LIỆU THÔ ---
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "


# ============================================================
# HÀM XỬ LÝ SỐ ĐIỆN THOẠI
# Kỹ thuật: replace() xóa dấu "-", isdigit() kiểm tra hợp lệ,
#           slicing [6:] lấy 4 số cuối để che
# ============================================================
def xu_ly_sdt(sdt_raw):
    # Bước 1: xóa khoảng trắng và dấu "-"
    sdt = sdt_raw.strip().replace("-", "")

    # Bước 2: kiểm tra có toàn chữ số không
    if sdt.isdigit():
        # Che 6 số đầu, giữ lại 4 số cuối
        return "******" + sdt[6:]
    else:
        return "Invalid Format"


# ============================================================
# HÀM PARSE: Tách raw_data thành danh sách nhân viên
# Kỹ thuật: split("|") tách nhân viên, split(";") tách trường,
#           strip()/upper()/title() chuẩn hóa từng trường
# ============================================================
def parse_data(raw_data):
    danh_sach = []

    # Tách từng nhân viên theo dấu "|"
    cac_nhan_vien = raw_data.split("|")

    for nhan_vien in cac_nhan_vien:
        # Tách từng trường theo dấu ";"
        parts = nhan_vien.split(";")

        ma_id     = parts[0].strip().upper()          # EMP-001
        ho_ten    = parts[1].strip().title()           # Nguyen Van A
        sdt       = xu_ly_sdt(parts[2])               # ******4321 hoặc Invalid
        phong_ban = parts[3].strip().upper()           # SALE

        # Lưu vào dict để dễ truy xuất
        danh_sach.append({
            "ma_id"    : ma_id,
            "ho_ten"   : ho_ten,
            "sdt"      : sdt,
            "phong_ban": phong_ban
        })

    return danh_sach


# ============================================================
# HÀM HIỂN THỊ MENU
# ============================================================
def hien_thi_menu():
    print("\n===== HE THONG QUAN LY NHAN SU =====")
    print("1. Hien thi chuoi du lieu goc")
    print("2. Chuan hoa du lieu va in bao cao")
    print("3. Tim kiem nhan vien theo ma ID")
    print("4. Thoat chuong trinh")
    print("=====================================")


# ============================================================
# HÀM IN BÁO CÁO DẠNG BẢNG
# Kỹ thuật: f-string với :<N căn lề trái từng cột
# ============================================================
def in_bao_cao(danh_sach):
    print("\n" + "=" * 55)
    print(f"{'MA ID':<12} {'HO TEN':<18} {'SDT':<12} {'PHONG BAN'}")
    print("=" * 55)

    for nv in danh_sach:
        print(f"{nv['ma_id']:<12} {nv['ho_ten']:<18} {nv['sdt']:<12} {nv['phong_ban']}")

    print("=" * 55)


# ============================================================
# HÀM TÌM KIẾM THEO MÃ ID
# Bẫy 2: strip().upper() để chuẩn hóa input trước khi so sánh
# ============================================================
def tim_kiem(danh_sach, ma_tim):
    # Chuẩn hóa mã tìm kiếm: xóa khoảng trắng + viết hoa
    ma_tim = ma_tim.strip().upper()

    for nv in danh_sach:
        if nv["ma_id"] == ma_tim:
            print("\n--- KET QUA TIM KIEM ---")
            print("Ma ID    : " + nv["ma_id"])
            print("Ho ten   : " + nv["ho_ten"])
            print("SDT      : " + nv["sdt"])
            print("Phong ban: " + nv["phong_ban"])
            return

    print("Khong tim thay nhan vien.")


# ============================================================
# KHỞI TẠO: Parse dữ liệu một lần duy nhất khi chạy chương trình
# ============================================================
danh_sach_nv = parse_data(raw_data)


# ============================================================
# VÒNG LẶP MENU CHÍNH
# Bẫy 3: lựa chọn ngoài 1-4 hoặc nhập chữ → thông báo lỗi
# ============================================================
while True:
    hien_thi_menu()
    lua_chon = input("Nhap lua chon (1-4): ")

    if lua_chon == "1":
        print("\nChuoi du lieu goc:")
        print(raw_data)

    elif lua_chon == "2":
        in_bao_cao(danh_sach_nv)

    elif lua_chon == "3":
        ma_tim = input("Nhap ma nhan vien can tim (vi du: EMP-001): ")
        tim_kiem(danh_sach_nv, ma_tim)

    elif lua_chon == "4":
        print("Thoat chuong trinh.")
        break

    # Bẫy 3: nhập sai hoặc nhập chữ
    else:
        print("Lua chon khong hop le, vui long nhap lai!")