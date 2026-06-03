raw_input = "   nGuyen vaN aN  ;  2004   "

NAM_HIEN_TAI = 2026

def hien_thi_menu():
    print("\n===== HE THONG XU LY THANH VIEN =====")
    print("1. Hien thi chuoi du lieu goc")
    print("2. Chuan hoa Ho ten va tinh Tuoi")
    print("3. Tao Ma ID va Email tu dong")
    print("4. Thoat chuong trinh")
    print("=====================================")


def tach_du_lieu():
    phan = raw_input.split(";")

    ho_ten = phan[0].strip().title()

    nam_sinh = phan[1].strip()

    return ho_ten, nam_sinh

while True:
    hien_thi_menu()
    lua_chon = input("Nhap lua chon cua ban (1-4): ")

    if lua_chon == "1":
        print("\nChuoi du lieu goc hien tai:")
        print("'", raw_input, "'")

    elif lua_chon == "2":
        ho_ten, nam_sinh = tach_du_lieu()
        tuoi = NAM_HIEN_TAI - int(nam_sinh)

        print("\n[KET QUA CHUAN HOA DU LIEU]:")
        print("- Ho va ten: " + ho_ten)
        print("- Tuoi hien tai: " + str(tuoi) + " tuoi")

    # --- CHỨC NĂNG 3: Tạo mã ID và Email ---
    elif lua_chon == "3":
        ho_ten, nam_sinh = tach_du_lieu()

        # Tách từng phần: Họ, Tên đệm, Tên chính
        cac_tu = ho_ten.split()
        ho          = cac_tu[0]   
        ten_dem     = cac_tu[1]   
        ten_chinh   = cac_tu[2]   

        email = (ho[0] + ten_dem[0] + ten_chinh).lower() + "@company.com"

        ma_id = ten_chinh.upper() + nam_sinh[-2:]

        print("\n" + "=" * 34)
        print(f"{'THE THANH VIEN MOI':^34}")
        print("=" * 34)
        print(f"{'Ho va ten':<12}: {ho_ten}")
        print(f"{'Ma ID':<12}: {ma_id}")
        print(f"{'Email':<12}: {email}")
        print("=" * 34)

    elif lua_chon == "4":
        print("\nChuong trinh da dung!")
        break

    else:
        print("\nLua chon khong hop le, vui long nhap lai!")