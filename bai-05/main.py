"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            k_text = input("Số thông báo: ")
            try:
                notices = latest(feed, k_text)
                for position, content in enumerate(notices, start=1):
                    print("%d. %s" % (position, content))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "2":
            content = input("Nội dung: ")
            try:
                push(feed, content)
                print("Đã thêm. Có %d thông báo." % feed.size)
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "3":
            i_text = input("Thứ tự: ")
            try:
                print(notice_at(feed, i_text))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "4":
            print("1. Đo thêm vào đầu")
            print("2. Đo đọc theo vị trí")
            bench_choice = input("Chọn phép đo: ").strip()
            if bench_choice == "1":
                print("n | list (ms) | danh sách liên kết (ms)")
                for size, list_ms, feed_ms in bench_front(FRONT_SIZES):
                    print("%d | %.2f | %.2f" % (size, list_ms, feed_ms))
            elif bench_choice == "2":
                print("n | list (ms) | danh sách liên kết (ms)")
                for size, list_ms, feed_ms in bench_index(INDEX_SIZES, number=20):
                    print("%d | %.3f | %.3f" % (size, list_ms, feed_ms))
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "5":
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
