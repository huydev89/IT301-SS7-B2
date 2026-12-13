from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    print("\n===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế\n2. Đặt ghế\n3. Hủy ghế\n4. Tìm ghế ngồi cùng nhau\n5. Thoát")


def main():
    hall = make_sample_hall()
    while True:
        show_menu()
        c = input("Chọn chức năng (1-5): ").strip()
        if c == "1":
            print(render(hall))
            trong, tong = free_count(hall)
            print(f"Còn trống {trong}/{tong} ghế")
        elif c == "2" or c == "3":
            s = input("Ghế (ví dụ C5): ")
            if c == "2":
                kq = book(hall, s)
                ten = "đặt"
            else:
                kq = cancel(hall, s)
                ten = "hủy"
            if " " in kq:
                print(f"Lỗi: {kq}")
            else:
                print(f"Đã {ten} ghế {kq}.")
        elif c == "4":
            s = input("Số người: ").strip()
            if not s.isdigit() or not 1 <= int(s) <= 10:
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
            else:
                kq = find_block(hall, int(s))
                if kq is None:
                    print("Không còn đủ ghế liền nhau.")
                else:
                    print(f"Gợi ý: {kq[0]} đến {kq[1]}")
        elif c == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
