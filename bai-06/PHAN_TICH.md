# Phân tích và thiết kế: màn hình bếp Jollibee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem màn hình | `choice = "1"` (`str`) | Danh sách `<mã> \| <món>` và `Đang hiện <k>/6 đơn` | Khi rỗng: `Đang hiện 0/6 đơn` |
| 2. Thêm đơn | `choice = "2"`, `text` (`str`) | `Đã thêm <mã>: <món>.` | - Đủ 6 đơn: in thêm `<mã cũ nhất> rời màn hình.`<br>- Sau khi xong đơn (còn chỗ): không đẩy đơn ra.<br>- Tên rỗng/toàn dấu cách hoặc > 40 ký tự: `Lỗi: Tên món phải có từ 1 đến 40 ký tự` |
| 3. Bếp làm xong đơn | `choice = "3"`, `text` (`str`) | `Đã xong <mã>: <món>.` (chấp nhận chữ thường/dấu cách) | - Mã không tồn tại: `Lỗi: Đơn <MÃ> không có trên màn hình` |
| 4. Đo 3 cách giữ N đơn | `choice = "4"` (`str`) | Bảng thời gian chạy (ms) với `N = 1000, 2000, 4000` | - Thêm `m < N` phần tử: giữ nguyên `m` phần tử đúng thứ tự |
| 5. Thoát / Nhập sai | `choice` (`str`) | Chọn `5`: `Bếp đóng ca. Tạm biệt!` và thoát | - Khác `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `board = make_board()` (5 đơn mẫu, `orders` là `deque(maxlen=6)`, `issued = 5`).
2. Vòng lặp vô hạn:
   - In menu chính và đọc lựa chọn `choice`.
   - `choice == "1"`: Duyệt `board.orders` in từng đơn và tổng số đơn hiện tại.
   - `choice == "2"`: Đọc tên món => gọi `add_order()` (kiểm tra độ dài `1..40`, lưu đơn cũ nhất nếu đầy, tăng `issued`, `append` vào `deque`) => in kết quả hoặc bắt `ValueError` in `Lỗi: ...`.
   - `choice == "3"`: Đọc mã đơn => gọi `finish()` (chuẩn hóa `.strip().upper()`, tìm và `.remove()` khỏi `deque`) => in kết quả hoặc bắt `ValueError` in `Lỗi: ...`.
   - `choice == "4"`: Gọi `bench_window((1000, 2000, 4000))` và in bảng kết quả.
   - `choice == "5"`: In lời chào và `break` kết thúc chương trình.
   - Các trường hợp khác: In thông báo lựa chọn không hợp lệ.

## 3. Ba cách giữ N phần tử gần nhất

| Cách | Mỗi lần thêm (Big-O theo N) | m lần thêm |
|---|---|---|
| del items[0] | o(n) | o(m.n) |
| cắt lát | o(n) | o(m.n) |
| deque(maxlen) | O(1) | O(m) |

Phiên bản Python, máy đo: Python 3.14

| N | del items[0] (ms) | cắt lát (ms) | deque (ms) |
|---|---|---|---|
| 1.000 | 3.5 | 17.9 | 0.5 |
| 2.000 | 5.5 | 32.3 | 0.5 |
| 4.000 | 8.7 | 85.6 | 0.5 |

Nhận xét khi N gấp đôi: `del items[0]` tăng ~1.6 lần, `cắt lát` tăng ~1.8–2.6 lần, trong khi `deque` giữ nguyên ~0.5 ms (O(1)).

## 4. finish và kết luận
- deque.remove() có độ phức tạp O(n), phù hợp với 6 đơn hàng; dữ liệu lớn nên kết hợp dict.
- Kết luận: Dùng deque(maxlen=6) giúp tự động xóa đơn cũ nhất, tiết kiệm bộ nhớ và thêm phần tử O(1).
