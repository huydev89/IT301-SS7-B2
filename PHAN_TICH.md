PHÂN TÍCH VÀ THIẾT KẾ

1. Input / Output
- 1 (xem): in sơ đồ và số ghế trống / tổng ghế.
- 2 (đặt), 3 (hủy): nhập tên ghế (str); hợp lệ -> đổi X/. và báo đã đặt/hủy; sai tên, ngoài phòng, đặt trùng hoặc hủy trống -> báo Lỗi.
- 4 (tìm khối): nhập k (1-10); in khối k ghế trống đầu tiên hoặc báo không đủ; sai số -> báo Lỗi.
- Menu: chọn 1-5; sai nhập lại.

2. Luồng chương trình
Tạo hall = make_sample_hall(), lặp đọc lựa chọn 1-4 chạy chức năng tương ứng, 5 thì thoát, khác nhập lại.

3. Sơ đồ tham chiếu; kiểm chứng bằng is
- [["."] * 3] * 2 làm cả 2 hàng trỏ chung 1 list (hall[0] is hall[1] -> True), sửa 1 hàng là đổi cả 2.
- Dùng vòng lặp tạo từng list riêng giúp các hàng độc lập (hall[0] is hall[1] -> False).

4. Công thức chỉ số và Big-O
- C5 -> r = ord('C') - 65 = 2, c = 5 - 1 = 4.
- Đặt ghế: O(1). Đếm ghế trống: O(R * C). Tìm khối ghế: O(R * C).
