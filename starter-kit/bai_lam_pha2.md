# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:** Lê Phước Lộc
- **Lớp:** CNTT5
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng: https://share.gemini.google/wKHzKapfUgqZ** 

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [ X] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                                                                                                                     [100%]
2 passed in 0.01s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng: Hàng rỗng không có "BH-111" nên roi_hang trả False, hàng giữ nguyên trạng thái rỗng (size() = 0, head và tail đều là None). | |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng | Đúng: Gỡ máy duy nhất "BH-111" thì roi_hang trả True, danh sách rỗng, size() = 0 và cả head lẫn tail đều được cập nhật về None. | |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới | Đúng: Gỡ máy cuối "BH-333" trả True, giữ nguyên thứ tự ['BH-111', 'BH-222'], size() = 2, head và tail khác None; khi gọi enqueue thêm "BH-444", máy mới được nối đúng vào cuối hàng thành ['BH-111', 'BH-222', 'BH-444'] với size() = 3. | |
| TH4. Mã bảo hành không có trong hàng | Đúng: Không tìm thấy "BH-999" nên roi_hang trả False, các phần tử, thứ tự, kích thước (2) và hai con trỏ head, tail đều được giữ nguyên. | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | `O(n)` | Trường hợp xấu nhất (máy nằm ở cuối hàng hoặc không tồn tại trong hàng), vòng lặp `while` phải duyệt tuyến tính qua toàn bộ `n` node từ `head` đến hết hàng đợi nên số lần so sánh tăng tỉ lệ thuận với `n`. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | `O(1)` | Khi đã có sẵn `current` và `prev`, thao tác gỡ node chỉ thực hiện một số hữu hạn phép gán con trỏ (`head`, `prev.next`, `tail`) và giảm `_size` đi `1` nên thời gian chạy cố định, không phụ thuộc vào `n`. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

**Không giảm**, độ phức tạp xấu nhất của cả `roi_hang` vẫn là `O(n)` (tổng `O(n) + O(1) = O(n)`). Vì hàm `roi_hang(value)` chỉ nhận vào giá trị `value` chứ không nhận sẵn tham chiếu tới node cần gỡ, nên dù danh sách liên kết đôi có thêm con trỏ `prev` giúp gỡ một node đã biết trong `O(1)`, thuật toán vẫn phải duyệt tuyến tính `O(n)` để tìm node đầu tiên khớp `value`.