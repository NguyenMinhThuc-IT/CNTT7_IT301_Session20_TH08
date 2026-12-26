"""Chương trình menu dòng lệnh tính tốc độ bốc dỡ Gemadept. Chạy: python main.py"""
from toc_do_boc_do import make_ships, hours_needed, check_hours, choose, add_ship, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GEMADEPT - TỐC ĐỘ BỐC DỠ NHỎ NHẤT =====")
    print("1. Xem hàng chờ cập bến")
    print("2. Thêm tàu")
    print("3. Chọn giải pháp")
    print("4. Tìm tốc độ nhỏ nhất")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    ships = make_ships()
    solution_id = "2"
    solver = choose(solution_id)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                for code, count in ships:
                    print(f"{code} | {count} container")

            case "2":
                code = input("Mã tàu (GMDxx): ")
                count_text = input("Số container: ")
                try:
                    added = add_ship(ships, code, count_text)
                    print(f"Đã thêm {added}")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                print("1. Thử lần lượt (1, 2, 3, ...)")
                print("2. Tìm nhị phân trên đáp án")
                sub = input("Chọn giải pháp (1-2): ").strip()
                try:
                    solver = choose(sub)
                    solution_id = sub
                    print(f"Đang dùng giải pháp {solution_id}")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "4":
                hours_text = input("Nhập số giờ giới hạn: ")
                try:
                    hours = check_hours(hours_text)
                    speed, checks = solver(ships, hours)
                    used = hours_needed(ships, speed)
                    print(f"Tốc độ nhỏ nhất: {speed} container/giờ, tổng {used}/{hours} giờ")
                    print(f"Giải pháp {solution_id}: {checks} lần kiểm tra")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "5":
                rows = benchmark()
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms) | kiểm tra 1 | kiểm tra 2")
                for n, ms1, ms2, c1, c2 in rows:
                    print(f"{n} | {ms1} | {ms2} | {c1} | {c2}")

            case "6":
                print("Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()