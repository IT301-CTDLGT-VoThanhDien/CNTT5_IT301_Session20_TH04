# Phân tích và thiết kế: cước taxi Vinasun

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng cước | Chuỗi `1` | Các bậc, ngưỡng và đơn giá đồng/km của xe đang chọn | Bảng cước lấy ngưỡng từ `LIMITS` và đơn giá từ `RATES`. |
| 2. Chọn loại xe | Chuỗi `2`, sau đó nhập `4` hoặc `7` | `Đang tính cho xe 4 chỗ` hoặc `Đang tính cho xe 7 chỗ` | Xe sai báo `Lỗi: Loại xe phải là 4 hoặc 7`. Menu tiếp tục dùng loại xe trước đó. |
| 3. Tính một chuyến | Chuỗi `3`, sau đó nhập quãng đường | Ví dụ `12.5 km \| bậc 3 \| 188.200đ` với xe 4 chỗ | Đúng ngưỡng 1, 10, 30 km thuộc bậc dưới. Xe 4 chỗ trả 154.200đ ở 10 km và 155.560đ ở 10.1 km. Các giá trị `0`, `1000`, `12.55`, `1,5`, `5.` và chữ đều báo `Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân`. |
| 4. Tính nhiều chuyến | Chuỗi `4`, sau đó nhập các quãng đường cách nhau bằng dấu chấm phẩy | Với xe 4 chỗ, `12.5; 0.8; 31` in ba dòng cước và `Tổng 3 chuyến: 635.000đ` | Bỏ mục trắng khi đánh số. `3; 0; 5` chỉ báo lỗi quãng đường kèm tiền tố `Lỗi: Chuyến thứ 2:`. Danh sách toàn mục trắng báo `Lỗi: Chưa nhập chuyến nào`. Bộ kiểm tra yêu cầu xử lý 100.000 chuyến trong 2 giây. |
| 5. Thoát | Chuỗi `5` | `Tạm biệt!` rồi kết thúc | Phím ngoài 1–5 báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu. |

## 2. Luồng chương trình và menu phụ

1. Chọn mặc định xe 4 chỗ. In menu chính và đọc lựa chọn.
2. Với lựa chọn 1, in bảng cước. Với lựa chọn 2, đọc loại xe ở menu phụ, kiểm tra trước khi cập nhật.
3. Với lựa chọn 3, đọc quãng đường, đổi sang số nguyên theo đơn vị 0,1 km, tra bậc, tính cước rồi in kết quả.
4. Với lựa chọn 4, tách danh sách, bỏ mục trắng và lần lượt xử lý từng chuyến. Chỉ in các dòng cước và tổng sau khi cả danh sách hợp lệ.
5. Với lựa chọn 5, in lời chào và kết thúc. Sau các thao tác khác, kể cả khi có lỗi nhập liệu, quay lại menu.

## 3. bisect_left hay bisect_right: bảng bậc

`bisect_left` trả vị trí của ngưỡng đầu tiên lớn hơn hoặc bằng quãng đường. `bisect_right` tìm ngưỡng đầu tiên lớn hơn hẳn. Vì chữ “đến” bao gồm chính ngưỡng, dùng `bisect_left(LIMITS, tenths)`. Cộng 1 vào chỉ số khi hiển thị.

| km | Đơn vị 0,1 km | Bậc với `bisect_left` | Bậc với `bisect_right` |
|---:|---:|---:|---:|
| 1.0 | 10 | 1 | 2 |
| 1.1 | 11 | 2 | 2 |
| 10.0 | 100 | 2 | 3 |
| 10.1 | 101 | 3 | 3 |
| 30.0 | 300 | 3 | 4 |
| 30.1 | 301 | 4 | 4 |

## 4. Cước lũy tiến: giải thuật, chạy tay 12.5 km

1. Đặt tổng cước và cận dưới bằng 0.
2. Tại mỗi bậc có ngưỡng trên, lấy giá trị nhỏ hơn giữa quãng đường và ngưỡng trên rồi trừ cận dưới. Nhân phần quãng đường này với đơn giá rồi chia 10 bằng phép chia nguyên.
3. Cộng cước của bậc vào tổng. Nếu đã tính hết quãng đường, trả tổng. Nếu còn, dùng ngưỡng vừa qua làm cận dưới của bậc kế tiếp. Bậc cuối tính toàn bộ phần còn lại.

| Bậc | Phần quãng đường xe 4 chỗ đi trong bậc | Cước |
|---:|---:|---:|
| 1 | 10 đơn vị | 10 × 12.000 ÷ 10 = 12.000đ |
| 2 | 100 − 10 = 90 đơn vị | 90 × 15.800 ÷ 10 = 142.200đ |
| 3 | 125 − 100 = 25 đơn vị | 25 × 13.600 ÷ 10 = 34.000đ |

Tổng là **188.200đ**. Mỗi đơn giá chỉ áp dụng cho đoạn trong bậc tương ứng. Lưu 12.5 km thành số nguyên 125 giúp biểu diễn chính xác mọi bước 0,1 km và so sánh đúng ở các ngưỡng. Tất cả đơn giá hiện tại chia hết cho 10 nên cước từng bậc là số nguyên đồng.

## 5. Thêm bậc mới; Big-O

Thêm ngưỡng vào đúng vị trí trong `LIMITS` để danh sách luôn tăng dần. Cập nhật mảng đơn giá của cả hai loại xe theo thứ tự các bậc, mỗi mảng có đúng `len(LIMITS) + 1` phần tử. Hàm tra bậc, hàm tính cước và bảng hiển thị tự đọc các thay đổi này. Với chuỗi `if … elif`, phải thêm hoặc sửa các nhánh so sánh theo ngưỡng mới.

Với `m` ngưỡng, tra bậc bằng tìm kiếm nhị phân mất `O(log(m + 1))` thời gian. Tính cước một chuyến duyệt tối đa `m + 1` bậc. Với số bậc cố định, thời gian xử lý danh sách tăng tuyến tính theo độ dài dữ liệu nhập.
