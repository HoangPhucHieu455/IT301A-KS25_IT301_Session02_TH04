"""Chương trình menu dòng lệnh bảng doanh số TGDĐ. Chạy: python main.py"""
from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking, best_and_worst,
                      count_kpi, average_sales)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In mỗi nhân viên một dòng có số thứ tự."""
    for index, member in enumerate(rows, start=1):
        print(f"{index}. {format_staff(member)}")


def view_menu(staff):
    """Chức năng 1, menu phụ: 1 theo thứ tự trong bảng, 2 xếp hạng doanh số giảm dần."""
    if not staff:
        print(EMPTY)
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    sub_choice = input("Chọn cách xem: ").strip()

    if sub_choice == "1":
        print_rows(staff)
    elif sub_choice == "2":
        print_rows(ranking(staff))
    else:
        print("Lựa chọn không hợp lệ.")


def update_menu(staff):
    """Chức năng 2, menu phụ: 1 cộng doanh số đơn mới, 2 xóa nhân viên nghỉ việc."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    sub_choice = input("Chọn thao tác: ").strip()

    if sub_choice == "1":
        code_input = input("Mã nhân viên: ")
        amount_input = input("Doanh số đơn mới (triệu): ")
        try:
            updated_member = add_sales(staff, code_input, amount_input)
            print(f"Đã cập nhật: {format_staff(updated_member)}")
        except ValueError as error:
            print(f"Lỗi: {error}")
    elif sub_choice == "2":
        code_input = input("Mã nhân viên: ")
        try:
            removed_member = remove_staff(staff, code_input)
            print(f"Đã xóa {removed_member[0]} - {removed_member[1]}. Còn {len(staff)} nhân viên.")
        except ValueError as error:
            print(f"Lỗi: {error}")
    else:
        print("Lựa chọn không hợp lệ.")


def stats_menu(staff):
    """Chức năng 4, menu phụ: 1 đếm nhân viên đạt KPI (hỏi ngưỡng), 2 doanh số trung bình."""
    if not staff:
        print(EMPTY)
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    sub_choice = input("Chọn thống kê: ").strip()

    if sub_choice == "1":
        kpi_input = input("Ngưỡng KPI (triệu): ")
        try:
            qualified_count = count_kpi(staff, kpi_input)
            threshold_val = int(kpi_input.strip())
            print(f"Đạt KPI {threshold_val} triệu: {qualified_count}/{len(staff)} nhân viên.")
        except ValueError as error:
            print(f"Lỗi: {error}")
    elif sub_choice == "2":
        avg_val = average_sales(staff)
        avg_text = f"{avg_val:.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {avg_text} triệu.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    staff = make_staff()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(staff)
        elif choice == "2":
            update_menu(staff)
        elif choice == "3":
            best_member, worst_member = best_and_worst(staff)
            if best_member is None:
                print(EMPTY)
            else:
                print(f"Cao nhất: {format_staff(best_member)}")
                print(f"Thấp nhất: {format_staff(worst_member)}")
        elif choice == "4":
            stats_menu(staff)
        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
