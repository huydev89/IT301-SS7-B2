BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    if type(rows) is not int or type(cols) is not int or rows < 1 or rows > 26 or cols < 1 or cols > 30:
        return "Kích thước phòng không hợp lệ"
    hall = []
    for _ in range(rows):
        hall.append(["."] * cols)
    return hall


def make_sample_hall():
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    lines = []
    for r in range(len(hall)):
        lines.append(f"{chr(65 + r)}  " + " ".join(hall[r]))
    lines.append("   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "="))
    return "\n".join(lines)


def parse_seat(hall, text):
    s = text.strip().upper()
    if len(s) < 2 or not ("A" <= s[0] <= "Z") or not s[1:].isdigit():
        return "Ghế không hợp lệ"
    r = ord(s[0]) - 65
    c = int(s[1:]) - 1
    if r < 0 or r >= len(hall) or c < 0 or c >= len(hall[0]):
        return "Ghế ngoài phòng chiếu"
    return r, c


def book(hall, text):
    pos = parse_seat(hall, text)
    if type(pos) == str:
        return pos
    r, c = pos
    name = f"{chr(65 + r)}{c + 1}"
    if hall[r][c] == "X":
        return f"Ghế {name} đã có người đặt"
    hall[r][c] = "X"
    return name


def cancel(hall, text):
    pos = parse_seat(hall, text)
    if type(pos) == str:
        return pos
    r, c = pos
    name = f"{chr(65 + r)}{c + 1}"
    if hall[r][c] == ".":
        return f"Ghế {name} chưa được đặt"
    hall[r][c] = "."
    return name


def free_count(hall):
    free = 0
    total = 0
    for row in hall:
        for seat in row:
            total += 1
            if seat == ".":
                free += 1
    return free, total


def find_block(hall, k):
    if k <= 0:
        return None
    for r in range(len(hall)):
        run = 0
        for c in range(len(hall[r])):
            if hall[r][c] == ".":
                run += 1
                if run == k:
                    ch = chr(65 + r)
                    return f"{ch}{c - k + 2}", f"{ch}{c + 1}"
            else:
                run = 0
    return None
