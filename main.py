def chay_kiosk_nhap_lieu():
    SO_LUONG_NHAN_VIEN = 3
    
    print("=" * 60)
    print("    HỆ THỐNG KIOSK NHẬP LIỆU NHÂN SỰ SỐ - TECHCORP")
    print("=" * 60)

    for i in range(1, SO_LUONG_NHAN_VIEN + 1):
        print(f"\n--- LƯỢT NHẬP THỨ {i}/{SO_LUONG_NHAN_VIEN} ---")
        
        ma_nv = input("Nhập mã nhân viên: ")
        ho_ten = input("Nhập họ và tên nhân viên: ")
        phong_ban = input("Nhập phòng ban công tác: ")

        if not ma_nv.strip() or not ho_ten.strip():
            print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        else:
            ma_nv_chuan = ma_nv.strip().upper()
            ho_ten_chuan = ho_ten.strip().title()
            phong_ban_chuan = phong_ban.strip() if phong_ban.strip() else "Chưa xếp phòng"

            print("\n" + "*" * 45)
            print("         PHIẾU HỒ SƠ NHÂN VIÊN ĐIỆN TỬ       ")
            print("*" * 45)
            print(f"  - Mã nhân viên : {ma_nv_chuan}")
            print(f"  - Họ và tên    : {ho_ten_chuan}")
            print(f"  - Phòng ban    : {phong_ban_chuan}")
            print(f"  - Trạng thái   : Sẵn sàng cấp tài khoản nội bộ")
            print("*" * 45)

    print("\n" + "=" * 60)
    print(" KIỂM TRA HOÀN TẤT: Đã duyệt qua danh sách 3 nhân sự hôm nay.")
    print("=" * 60)

if __name__ == "__main__":
    chay_kiosk_nhap_lieu()