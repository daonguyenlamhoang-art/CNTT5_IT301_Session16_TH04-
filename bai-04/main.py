"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            break

        if choice == "1":
            if not passengers:
                print("Không còn khách chờ")
            else:
                ordered = boarding_order(passengers)
                for idx, (ticket, group, seat) in enumerate(ordered, 1):
                    print("%d. %s | %s | ghế %s" % (idx, ticket, group, seat))
        elif choice == "2":
            ticket = input("Mã vé: ")
            group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            seat = input("Ghế: ")
            try:
                added_ticket = check_in(passengers, ticket, group, seat)
                print("Đã check-in %s" % added_ticket)
            except ValueError as err:
                print("Lỗi: %s" % err)
        elif choice == "3":
            if not passengers:
                print("Không còn khách chờ")
            else:
                k_text = input("Số khách muốn mời: ")
                try:
                    invited = board(passengers, k_text)
                    print("Mời lên máy bay: %s" % ", ".join(invited))
                except ValueError as err:
                    print("Lỗi: %s" % err)
        elif choice == "4":
            print("Còn %d khách chờ. Tạm biệt!" % len(passengers))
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
