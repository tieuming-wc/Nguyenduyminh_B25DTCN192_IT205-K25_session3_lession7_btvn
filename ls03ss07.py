raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
def xu_ly_nhan_vien(nhan_vien):
    thong_tin = nhan_vien.strip().split(";")
    ma_nhan_vien = thong_tin[0].strip().upper()
    ho_ten = thong_tin[1].strip().title()
    so_dien_thoai = thong_tin[2].strip().replace("-", "")
    if so_dien_thoai.isdigit():
        so_dien_thoai = "******" + so_dien_thoai[-4:]
    else:
        so_dien_thoai = "Invalid Format"
    phong_ban = thong_tin[3].strip().upper()
    return ma_nhan_vien, ho_ten, so_dien_thoai, phong_ban
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu")
    print("3. Tìm nhân viên theo mã")
    print("4. Thoát")
    lua_chon = input("Nhập lựa chọn: ").strip()
    if not lua_chon.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue
    lua_chon = int(lua_chon)
    # Chức năng 1
    if lua_chon == 1:
        print("\nDữ liệu gốc:")
        print(raw_data)
    # Chức năng 2
    elif lua_chon == 2:
        danh_sach_nhan_vien = raw_data.split("|")
        print("\n{:<10} {:<20} {:<20} {:<10}".format("MÃ", "HỌ TÊN", "SĐT", "PHÒNG BAN"))
        print("-" * 65)
        for nhan_vien in danh_sach_nhan_vien:
            ma, ten, sdt, phong = xu_ly_nhan_vien(nhan_vien)
            print("{:<10} {:<20} {:<20} {:<10}".format(ma, ten, sdt, phong))
    # Chức năng 3
    elif lua_chon == 3:
        ma_can_tim = input("Nhập mã nhân viên: ").strip().upper()
        danh_sach_nhan_vien = raw_data.split("|")
        tim_thay = False
        for nhan_vien in danh_sach_nhan_vien:
            ma, ten, sdt, phong = xu_ly_nhan_vien(nhan_vien)
            if ma == ma_can_tim:
                print("\nThông tin nhân viên:")
                print("Mã:", ma)
                print("Họ tên:", ten)
                print("SĐT:", sdt)
                print("Phòng ban:", phong)
                tim_thay = True
                break
        if not tim_thay:
            print("Không tìm thấy nhân viên")
    # Chức năng 4
    elif lua_chon == 4:
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ!")
#input chuỗi, nhân viên, phân cách bởi |, có id, họ tên, sdt, phòng ban
#output: in ra bảng, dữ liệu, kết quả tìm kiếm, thông báo lỗi
# strip để xóa khoảng trắng, split để tách dữ liệu, upper viết hoa, title chuẩn hóa tên, replace xóa dấu, isdigit kiểm tra sdt hợp lệ
