"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng cửa hàng Thế Giới Di Động (TGDĐ) Quận 7.

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn. Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    """Nhân viên có mã code (không phân biệt hoa thường, bỏ khoảng trắng) hoặc None."""
    target_code = code.strip().upper()
    for member in staff:
        if member[0].upper() == target_code:
            return member
    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới cho nhân viên, trả về nhân viên đó. Lỗi (bảng giữ nguyên):
    "Không có nhân viên <MÃ>", "Doanh số phải là số nguyên dương"."""
    clean_code = code.strip().upper()
    if not clean_code:
        raise ValueError("Mã nhân viên không được để trống")

    target_member = find_staff(staff, clean_code)
    if target_member is None:
        raise ValueError(f"Không có nhân viên {clean_code}")

    added_sales = parse_positive(amount_text, "Doanh số phải là số nguyên dương")
    target_member[2] += added_sales
    return target_member


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc, trả về nhân viên đã xóa; không có báo ValueError("Không có nhân viên <MÃ>")."""
    clean_code = code.strip().upper()
    for index, member in enumerate(staff):
        if member[0].upper() == clean_code:
            return staff.pop(index)
    raise ValueError(f"Không có nhân viên {clean_code}")


def ranking(staff):
    """List mới xếp doanh số giảm dần; bằng nhau giữ thứ tự trong bảng; không làm đổi thứ tự của staff."""
    # Dùng sorted() tạo danh sách mới; Timsort ổn định nên doanh số bằng nhau vẫn giữ thứ tự gốc
    return sorted(staff, key=lambda member: -member[2])


def best_and_worst(staff):
    """(nhân viên doanh số cao nhất, thấp nhất) tìm trong MỘT lượt duyệt, không sắp xếp; bằng nhau lấy người đứng trước.
    Bảng rỗng trả (None, None)."""
    if not staff:
        return None, None

    highest_member = staff[0]
    lowest_member = staff[0]

    # Duyệt đúng một vòng qua phần còn lại; dùng > và < để giữ người đứng trước khi bằng nhau
    for index in range(1, len(staff)):
        member = staff[index]
        if member[2] > highest_member[2]:
            highest_member = member
        if member[2] < lowest_member[2]:
            lowest_member = member

    return highest_member, lowest_member


def count_kpi(staff, threshold_text):
    """Số nhân viên có doanh số >= ngưỡng; ngưỡng sai báo ValueError("Ngưỡng KPI phải là số nguyên dương")."""
    kpi_threshold = parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    qualified_count = 0

    for member in staff:
        if member[2] >= kpi_threshold:
            qualified_count += 1

    return qualified_count


def average_sales(staff):
    """Doanh số trung bình (số thực) hoặc None khi bảng rỗng."""
    if not staff:
        return None

    total_sales = 0
    for member in staff:
        total_sales += member[2]

    return total_sales / len(staff)
