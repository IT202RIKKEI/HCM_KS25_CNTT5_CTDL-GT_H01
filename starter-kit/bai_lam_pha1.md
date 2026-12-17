# BÀI LÀM PHA 1 – HACKATHON 01
# pha 1 nha thầy e commit lại cho thầy dễ xem
- **Mã đề:** 10
- **Họ tên:** Lê Phước Lộc
- **Lớp:** CNTT5
- **Link repository:** https://github.com/it202rikkei/HCM_KS25_CNTT5_CTDL-GT_H01
- **Hệ điều hành (Windows/macOS):** window
- **Phiên bản Python (gõ `python --version`):** Python 3.14.2

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_may | o(N) | Duyệt qua toàn bộ mảng danh sách máy để tìm ra được mã bảo hành của máy đó nên tốn o(N) |
| loc_trung | o(n^2) | vòng lặp for duyệt qua n ở mỗi lần, toán tử not in phải duyệ tuyến tính qua list kết quả |
| goi_het | o(N^2) |vòng lặp while chạy n lần gọi cho ds.pop(0) đầu tốn o(n) để dịch chuyển toàn bộ phần tử còn lại lên đằng trước|

## 4.2. Hàng máy chờ kiểm tra

> Chấm trực tiếp trên file phonedoc/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [ X ] enqueue
- [  X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [  X] size

## 4.3. Lịch bảo hành có nút Hoàn tác

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [ X] huy_bao_hanh
- [ X] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [ X] hoan_tac đẩy thao tác vào _lam_lai
- [ X] lam_lai
- [ X] dat_bao_hanh, huy_bao_hanh xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file phonedoc/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
ABBA

```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range

```

### b) Nguyên nhân

trong trường hợp ABBA, phần tử cuối cùng sẽ là 0, mà thcs hiện tại đang kiểm tra là 1, bỏ qua trường hợp 0 nên python k biết lấy 0 ở đâu ra nên báo lỗi index


