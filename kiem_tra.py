import main
from ghe_cgv import make_hall, make_sample_hall, parse_seat, book, cancel, free_count, find_block

KEYS = ['1', '4', '3', '2', 'a5', '2', 'A5', '3', 'c6', '3', 'C6', '2', 'F1', '2', 'B11', '2', '5B', '4', '10', '4', '11', '1', 'x', '5']


def check_make():
    hall = make_hall(3, 4)
    if hall != [["."] * 4] * 3:
        return "phòng 3x4 sai"
    hall[0][1] = "X"
    if hall[1][1] != "." or hall[2][1] != "." or hall[0] is hall[1]:
        return "các hàng đang dùng chung list"
    for r, c in [(0, 5), (27, 5), (5, 0), (5, 31), (2.0, 5), ("5", 5)]:
        if make_hall(r, c) != "Kích thước phòng không hợp lệ":
            return "sai lỗi kích thước"
    return None


def check_parse():
    hall = make_hall(5, 10)
    if parse_seat(hall, " c5 ") != (2, 4) or parse_seat(hall, "A10") != (0, 9) or parse_seat(hall, "E1") != (4, 0):
        return "đổi tên ghế sai"
    for bad in ["5B", "C", "CC5", "C-1", ""]:
        if parse_seat(hall, bad) != "Ghế không hợp lệ":
            return f"sai lỗi {bad}"
    for bad in ["F1", "A11", "A0"]:
        if parse_seat(hall, bad) != "Ghế ngoài phòng chiếu":
            return f"sai lỗi {bad}"
    return None


def check_book_cancel():
    hall = make_sample_hall()
    if free_count(hall) != (44, 50):
        return "đếm ghế trống sai"
    if book(hall, "a5") != "A5" or hall[0][4] != "X":
        return "đặt ghế sai"
    if book(hall, "A5") != "Ghế A5 đã có người đặt":
        return "đặt trùng sai"
    if cancel(hall, "c6") != "C6" or hall[2][5] != ".":
        return "hủy ghế sai"
    if cancel(hall, "C6") != "Ghế C6 chưa được đặt":
        return "hủy ghế trống sai"
    if free_count(hall) != (44, 50):
        return "số ghế trống sau hủy sai"
    return None


def check_block():
    hall = make_sample_hall()
    if find_block(hall, 2) != ("A1", "A2") or find_block(hall, 3) != ("A5", "A7"):
        return "tìm khối ghế sai"
    if find_block(hall, 10) != ("B1", "B10") or find_block(hall, 11) is not None:
        return "tìm khối biên sai"
    book(hall, "A6")
    if find_block(hall, 4) != ("A7", "A10") or find_block(make_hall(1, 1), 1) != ("A1", "A1"):
        return "tìm khối cuối hàng sai"
    return None


def check_big():
    hall = make_hall(26, 30)
    for r in range(26):
        for c in range(0, 30, 2):
            hall[r][c] = "X"
    for _ in range(2000):
        got = find_block(hall, 2)
    if got is not None:
        return "phòng 26x30 sai"
    return None


def check_cli():
    inputs = KEYS[:]
    out = []

    def fake_input(prompt=""):
        return inputs.pop(0)

    def fake_print(s=""):
        out.append(str(s))

    main.input = fake_input
    main.print = fake_print
    main.main()

    text = "\n".join(out)
    lines = [
        "A  . . X X . . . . . .", "Còn trống 44/50 ghế", "Gợi ý: A5 đến A7", "Đã đặt ghế A5.", "Lỗi: Ghế A5 đã có người đặt",
        "Đã hủy ghế C6.", "Lỗi: Ghế C6 chưa được đặt", "Lỗi: Ghế ngoài phòng chiếu", "Lỗi: Ghế ngoài phòng chiếu", "Lỗi: Ghế không hợp lệ",
        "Gợi ý: B1 đến B10", "Lỗi: Số người phải là số nguyên từ 1 đến 10", "A  . . X X X . . . . .", "Còn trống 44/50 ghế",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Chúc quý khách xem phim vui vẻ!",
    ]
    pos = 0
    for line in lines:
        k = text.find(line, pos)
        if k < 0:
            return f'thiếu "{line}"'
        pos = k + len(line)
    return None


CHECKS = [
    ("tạo phòng: mỗi hàng một list riêng", check_make),
    ("đọc tên ghế", check_parse),
    ("đặt, hủy ghế và đếm ghế trống", check_book_cancel),
    ("tìm k ghế trống liền nhau", check_block),
    ("phòng 26 x 30", check_big),
    ("chạy thử main.py với các thao tác mẫu", check_cli),
]


if __name__ == "__main__":
    passed = 0
    for name, check in CHECKS:
        err = check()
        if err is None:
            print("ĐẠT      |", name)
            passed += 1
        else:
            print("CHƯA ĐẠT |", name, "-", err)
    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")
