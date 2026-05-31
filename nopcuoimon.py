import json

players = []


# ================= HÀM XỬ LÝ =================

def tinh_diem_danh_hieu(ban_thang, kien_tao):
    diem = (ban_thang * 2) + kien_tao

    if diem > 40:
        danh_hieu = "Vàng"
    elif diem > 20:
        danh_hieu = "Bạc"
    else:
        danh_hieu = "Đồng"

    return diem, danh_hieu


def doc_file():
    global players
    try:
        with open("data.json", "r", encoding="utf-8") as f:
            players = json.load(f)
        print("Đọc file thành công!")
    except:
        players = []
        print("Chưa có dữ liệu.")


def ghi_file():
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(players, f, ensure_ascii=False, indent=4)


def hien_thi():
    if len(players) == 0:
        print("Danh sách trống.")
        return

    print("\nDANH SÁCH CẦU THỦ")

    for ct in players:
        print(ct)


def them():
    ma = input("Nhập mã cầu thủ: ")

    for ct in players:
        if ct["ma_ct"] == ma:
            print("Mã đã tồn tại!")
            return

    ten = input("Nhập tên: ")

    so_tran = int(input("Nhập số trận: "))
    ban_thang = int(input("Nhập bàn thắng: "))
    kien_tao = int(input("Nhập kiến tạo: "))

    if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
        print("Dữ liệu không hợp lệ!")
        return

    diem, danh_hieu = tinh_diem_danh_hieu(ban_thang, kien_tao)

    cau_thu = {
        "ma_ct": ma,
        "ten_ct": ten,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_thanh_tich": diem,
        "danh_hieu": danh_hieu
    }

    players.append(cau_thu)

    ghi_file()

    print("Thêm thành công!")


def cap_nhat():
    ma = input("Nhập mã cầu thủ: ")

    for ct in players:
        if ct["ma_ct"] == ma:

            ct["ban_thang"] = int(input("Nhập bàn thắng mới: "))
            ct["kien_tao"] = int(input("Nhập kiến tạo mới: "))

            diem, danh_hieu = tinh_diem_danh_hieu(
                ct["ban_thang"],
                ct["kien_tao"]
            )

            ct["diem_thanh_tich"] = diem
            ct["danh_hieu"] = danh_hieu

            ghi_file()

            print("Cập nhật thành công!")
            return

    print("Không tìm thấy cầu thủ.")


def xoa():
    ma = input("Nhập mã cần xoá: ")

    for ct in players:
        if ct["ma_ct"] == ma:

            chon = input("Bạn có chắc muốn xóa? (y/n): ")

            if chon.lower() == "y":
                players.remove(ct)
                ghi_file()
                print("Đã xóa.")

            return

    print("Không tìm thấy.")


def tim_kiem():
    keyword = input("Nhập mã hoặc tên: ").lower()

    for ct in players:

        if keyword in ct["ma_ct"].lower() or keyword in ct["ten_ct"].lower():
            print(ct)


def sap_xep():
    print("1. Theo điểm")
    print("2. Theo bàn thắng")

    chon = input("Chọn: ")

    if chon == "1":
        players.sort(
            key=lambda x: x["diem_thanh_tich"],
            reverse=True
        )

    elif chon == "2":
        players.sort(
            key=lambda x: x["ban_thang"],
            reverse=True
        )

    hien_thi()


def thong_ke_danh_hieu():

    vang = 0
    bac = 0
    dong = 0

    for ct in players:

        if ct["danh_hieu"] == "Vàng":
            vang += 1

        elif ct["danh_hieu"] == "Bạc":
            bac += 1

        else:
            dong += 1

    print("Vàng:", vang)
    print("Bạc:", bac)
    print("Đồng:", dong)


def nhieu_it_nhat():

    if len(players) == 0:
        print("Danh sách trống.")
        return

    max_diem = max(players, key=lambda x: x["diem_thanh_tich"])
    min_diem = min(players, key=lambda x: x["diem_thanh_tich"])

    print("\nCầu thủ thành tích cao nhất:")
    print(max_diem)

    print("\nCầu thủ thành tích thấp nhất:")
    print(min_diem)


# ================= MENU =================

while True:

    print("""
===== QUẢN LÝ CẦU THỦ BÓNG ĐÁ =====

1. Hiển thị danh sách
2. Thêm mới cầu thủ
3. Cập nhật cầu thủ
4. Xóa cầu thủ
5. Tìm kiếm cầu thủ
6. Sắp xếp danh sách
7. Thống kê danh hiệu
8. Thống kê số lượng theo danh hiệu
9. Nhiều / ít thành tích nhất
10. Thoát
""")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        doc_file()
        hien_thi()

    elif choice == "2":
        them()

    elif choice == "3":
        cap_nhat()

    elif choice == "4":
        xoa()

    elif choice == "5":
        tim_kiem()

    elif choice == "6":
        sap_xep()

    elif choice == "7":
        thong_ke_danh_hieu()

    elif choice == "8":
        thong_ke_danh_hieu()

    elif choice == "9":
        nhieu_it_nhat()

    elif choice == "10":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ.")