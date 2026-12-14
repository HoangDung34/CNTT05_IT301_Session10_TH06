"""Chương trình menu dòng lệnh màn hình bếp Jollibee. Chạy: python main.py"""
from man_hinh_bep import make_board, add_order, finish, bench_window

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình")
    print("2. Thêm đơn")
    print("3. Bếp làm xong đơn")
    print("4. Đo ba cách giữ N đơn gần nhất")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    board = make_board()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            for code, item in board.orders:
                print(f"{code} | {item}")
            print(f"Đang hiện {len(board.orders)}/{board.orders.maxlen} đơn")
        elif choice == "2":
            text = input("Món: ")
            try:
                new_order, evicted = add_order(board, text)
                print(f"Đã thêm {new_order[0]}: {new_order[1]}.")
                if evicted is not None:
                    print(f"{evicted[0]} rời màn hình.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            text = input("Mã đơn: ")
            try:
                done_order = finish(board, text)
                print(f"Đã xong {done_order[0]}: {done_order[1]}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            rows = bench_window(SIZES)
            print("n | del items[0] (ms) | cắt lát (ms) | deque (ms)")
            for n, t_del, t_slice, t_deque in rows:
                print(f"{n} | {t_del} | {t_slice} | {t_deque}")
        elif choice == "5":
            print("Bếp đóng ca. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()