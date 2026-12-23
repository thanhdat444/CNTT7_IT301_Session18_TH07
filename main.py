"""Chương trình menu dòng lệnh hợp nhất đơn flash sale Shopee. Chạy: python main.py"""
from flash_sale import make_servers, choose, allocate, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - FLASH SALE 10:00 =====")
    print("1. Xem đơn của hai máy chủ")
    print("2. Chọn giải pháp hợp nhất")
    print("3. Xem danh sách đơn hợp nhất")
    print("4. Phân bổ hàng")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_orders(rows):
    """Có sẵn. In từng dòng "1. 10:00:01 | SP10001 | 2 sp"."""
    for k, (time, code, quantity) in enumerate(rows, 1):
        print("%d. %s | %s | %d sp" % (k, time, code, quantity))


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    server_a, server_b = make_servers()
    selected = "2"
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
            if choice == "1":
                print("Máy chủ A:")
                show_orders(server_a)
                print("Máy chủ B:")
                show_orders(server_b)
            elif choice == "2":
                print("1. Nối rồi Merge sort")
                print("2. Trộn hai danh sách đã xếp")
                which = input("Chọn giải pháp (1-2): ")
                try:
                    choose(which)
                    selected = str(which).strip()
                    print("Đang dùng giải pháp " + selected)
                except ValueError as error:
                    print("Lỗi: " + str(error))
            elif choice == "3":
                merged, comparisons = choose(selected)(server_a, server_b)
                show_orders(merged)
                print("Giải pháp %s: %d đơn, %d phép so sánh" % (selected, len(merged), comparisons))
            elif choice == "4":
                stock_text = input("Nhập số hàng trong kho: ")
                try:
                    merged, _ = choose(selected)(server_a, server_b)
                    delivered = allocate(merged, stock_text)
                    for code, quantity in delivered:
                        print("%s nhận %d sp" % (code, quantity))
                    print("Giao cho %d đơn" % len(delivered))
                except ValueError as error:
                    print("Lỗi: " + str(error))
            elif choice == "5":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms) | so sánh 1 | so sánh 2")
                for size, time_1, time_2, count_1, count_2 in benchmark():
                    print("%d | %.1f | %.1f | %d | %d" % (size, time_1, time_2, count_1, count_2))
            elif choice == "6":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except (EOFError, KeyboardInterrupt):
            print("Tạm biệt!")
            break


if __name__ == "__main__":
    main()
