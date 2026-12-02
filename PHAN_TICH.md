# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | `sub_choice` (`str`: `"1"` thứ tự bảng, `"2"` xếp hạng) | In từng dòng `<STT>. <Mã> \| <Họ tên> \| <Doanh số> triệu` (cách `2` giảm dần theo doanh số, bằng nhau giữ thứ tự bảng gốc, không đổi `staff`) | - Bảng rỗng: in ngay `Chưa có nhân viên nào.`<br>- `sub_choice` ngoài `"1"`, `"2"`: `Lựa chọn không hợp lệ.` |
| 2 (2 thao tác) | `sub_choice` (`str`: `"1"` cộng doanh số, `"2"` xóa nghỉ việc), `code` (`str`), và nếu chọn `"1"` nhập thêm `amount_text` (`str`) | - Thao tác `1`: cộng doanh số và in `Đã cập nhật: <Mã> \| <Họ tên> \| <Doanh số mới> triệu`<br>- Thao tác `2`: xóa khỏi bảng và in `Đã xóa <Mã> - <Họ tên>. Còn <n> nhân viên.` | Bảng giữ nguyên, in:<br>- `Lỗi: Không có nhân viên <MÃ>`<br>- `Lỗi: Doanh số phải là số nguyên dương` (`0`, âm, thực, chữ, rỗng)<br>- `sub_choice` sai: `Lựa chọn không hợp lệ.` |
| 3 (Cao nhất & thấp nhất) | Không nhập thêm | Hai dòng:<br>`Cao nhất: <Mã> \| <Họ tên> \| <Doanh số> triệu`<br>`Thấp nhất: <Mã> \| <Họ tên> \| <Doanh số> triệu`<br>(nếu bằng nhau lấy người đứng trước trong bảng) | Bảng rỗng: `Chưa có nhân viên nào.` |
| 4 (2 thống kê) | `sub_choice` (`str`: `"1"` đạt KPI, `"2"` trung bình); nếu chọn `"1"` nhập `kpi_input` (`str`) | - Thống kê `1`: `Đạt KPI <ngưỡng> triệu: <k>/<n> nhân viên.` (`doanh số >= ngưỡng`)<br>- Thống kê `2`: `Doanh số trung bình: <x,y> triệu.` (1 chữ số thập phân, dấu phẩy) | - Bảng rỗng: in ngay `Chưa có nhân viên nào.` (không chia cho `0`)<br>- Ngưỡng KPI sai (`0`, âm, chữ...): `Lỗi: Ngưỡng KPI phải là số nguyên dương`<br>- `sub_choice` sai: `Lựa chọn không hợp lệ.` |
| Menu chính, menu phụ | Menu chính `choice` (`str` `1..5`), menu phụ `sub_choice` (`str`) | Thực thi chức năng tương ứng; chọn `5` ở menu chính in `Đã chốt bảng doanh số. Tạm biệt!` và kết thúc | Menu phụ sai: `Lựa chọn không hợp lệ.`<br>Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```plaintext
BƯỚC 1: Khởi tạo staff = make_staff() (bản sao 5 nhân viên mẫu).
BƯỚC 2: Vòng lặp chính (while True):
    2.1. Hiển thị menu chính 1..5 và đọc choice.
    2.2. Xử lý theo choice:
        - choice == "1" (Xem bảng doanh số):
            + Nếu staff rỗng -> in "Chưa có nhân viên nào." và quay lại menu chính.
            + Hỏi cách xem ("1" hoặc "2"):
                * "1": in trực tiếp staff.
                * "2": gọi ranking(staff) (trả về bản sao đã sắp xếp giảm dần) rồi in.
                * Khác: in "Lựa chọn không hợp lệ."
        - choice == "2" (Cập nhật nhân viên):
            + Hỏi thao tác ("1": cộng doanh số, "2": xóa nhân viên).
            + Nếu "1": đọc mã, doanh số đơn mới -> gọi add_sales trong try/except ValueError.
            + Nếu "2": đọc mã -> gọi remove_staff trong try/except ValueError.
            + Khác: in "Lựa chọn không hợp lệ."
        - choice == "3" (Cao nhất và thấp nhất):
            + Gọi best_and_worst(staff) duyệt đúng một vòng qua danh sách.
            + Nếu trả về (None, None) -> in "Chưa có nhân viên nào."
            + Ngược lại -> in dòng "Cao nhất: ..." và "Thấp nhất: ...".
        - choice == "4" (Thống kê):
            + Nếu staff rỗng -> in "Chưa có nhân viên nào." và quay lại menu chính.
            + Hỏi loại thống kê ("1": đạt KPI, "2": doanh số trung bình):
                * "1": đọc ngưỡng KPI -> gọi count_kpi trong try/except ValueError.
                * "2": gọi average_sales(staff), định dạng 1 chữ số thập phân thay '.' bằng ','.
                * Khác: in "Lựa chọn không hợp lệ."
        - choice == "5" (Thoát):
            + In "Đã chốt bảng doanh số. Tạm biệt!" rồi break.
        - Lựa chọn khác:
            + In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Xếp hạng: sort() hay sorted()

- **So sánh `staff.sort(...)` và `sorted(staff, ...)`:**
  - `staff.sort(key=lambda s: -s[2])` sắp xếp **trực tiếp tại chỗ (in-place)** làm thay đổi vĩnh viễn thứ tự phần tử của danh sách gốc `staff` (dù Timsort vẫn dùng tới $O(n)$ bộ nhớ tạm cho mảng con khi trộn). Hậu quả là thứ tự bảng chấm công gốc bị phá hỏng: xem lại theo thứ tự bảng (cách 1) sẽ ra thứ tự xếp hạng, và quy tắc ưu tiên người đứng trước trong bảng chấm công gốc bị sai lệch ở các thao tác sau.
  - `sorted(staff, key=lambda s: -s[2])` tạo một **danh sách mới** chứa `n` tham chiếu tới các phần tử hiện có (tốn **$O(n)$ bộ nhớ phụ**) và giữ nguyên hoàn toàn thứ tự của `staff` gốc. Đồng thời thuật toán Timsort có tính ổn định (*stable*), nên hai nhân viên bằng doanh số (`NV02` và `NV04` cùng 95 triệu) vẫn giữ đúng thứ tự `NV02` đứng trước `NV04`.
- **Lựa chọn:** Chọn **`sorted(staff, key=lambda member: -member[2])`** vì đáp ứng bắt buộc yêu cầu nghiệp vụ giữ nguyên thứ tự bảng gốc để chấm công và bảo toàn thứ tự ưu tiên khi đồng hạng.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt (`best_and_worst`) | $O(n)$ | $O(1)$ |
| Sắp xếp rồi lấy đầu, cuối (`sorted(staff, ...)` lấy `[0]` và `[-1]`) | $O(n \log n)$ | $O(n)$ |

- **Giải thích:**
  - Với **một lượt duyệt**, ta chỉ giữ 2 biến tham chiếu `highest_member` và `lowest_member` khởi tạo bằng `staff[0]`, sau đó đi qua `n - 1` nhân viên còn lại; dùng phép so sánh ngặt `>` cho cao nhất và `<` cho thấp nhất để tự động giữ người xuất hiện trước khi doanh số bằng nhau. Khi chuỗi cửa hàng lên tới 200.000 nhân viên, cách một lượt chỉ tốn thời gian tuyến tính $O(n)$ và $O(1)$ bộ nhớ phụ, nhanh hơn và tiết kiệm RAM hơn hẳn so với sắp xếp toàn bộ danh sách ($O(n \log n)$ thời gian, $O(n)$ bộ nhớ phụ).
