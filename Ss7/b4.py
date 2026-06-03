
so_phieu = int(input("Nhap so luong phieu dang ky can xu ly: "))

if so_phieu <= 0:
    print("So luong phieu dang ky khong hop le.")
else:
    for phieu in range(1, so_phieu + 1):
        print("\n--- Phieu dang ky so " + str(phieu) + " ---")
        chuoi_dang_ky = input("Nhap thong tin dang ky (Ho ten | Khoa hoc | Ma HV | Email): ")

        parts = chuoi_dang_ky.split("|")

        if len(parts) < 4:
            print("Du lieu dang ky khong hop le. Bo qua phieu nay.")
            continue

        ho_ten   = parts[0].strip().title()

        ten_khoa = parts[1].strip().title()

        ma_hv    = parts[2].strip().upper()

        email    = parts[3].strip().lower()

        if "@" not in email:
            print("Email khong hop le. Bo qua phieu nay.")
            continue

        if len(ma_hv) < 5:
            print("Ma hoc vien khong hop le. Bo qua phieu nay.")
            continue

        ten_khoa_ma = ten_khoa.upper().replace(" ", "-")
        ma_xac_nhan = ma_hv + "_" + ten_khoa_ma

        print("===== PHIEU DANG KY DA CHUAN HOA =====")
        print("Hoc vien  : " + ho_ten)
        print("Khoa hoc  : " + ten_khoa)
        print("Ma hoc vien: " + ma_hv)
        print("Email     : " + email)
        print("Ma xac nhan: " + ma_xac_nhan)
        print("=======================================")
