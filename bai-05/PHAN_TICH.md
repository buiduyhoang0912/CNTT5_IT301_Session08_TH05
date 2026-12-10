# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp sai / thông báo |
|---|---|---|---|
| Xem thông báo mới nhất | Chọn `1`, nhập số nguyên dương `k` | In tối đa k dòng theo thứ tự mới nhất trước; nếu `k > size`, in toàn bộ; bảng rỗng không in dòng nào | `0`, số âm, chữ hoặc rỗng: `Lỗi: Số thông báo phải là số nguyên dương` |
| Thêm thông báo | Chọn `2`, nội dung từ 1 đến 60 ký tự sau khi bỏ khoảng trắng đầu/cuối | Thêm tại `head`, in `Đã thêm. Có n thông báo.` | Nội dung rỗng hoặc dài hơn 60 ký tự: `Lỗi: Thông báo phải có từ 1 đến 60 ký tự` |
| Xem theo thứ tự | Chọn `3`, nhập thứ tự i từ 1 đến size | In nội dung thông báo thứ i; i = 1 là `head`, i = size là cũ nhất | Ngoài phạm vi hoặc không phải số nguyên: `Lỗi: Thứ tự phải từ 1 đến <size hiện tại>` |
| Đo thêm vào đầu | Chọn `4`, rồi chọn `1` | In thời gian thêm n mục vào đầu Python `list` và `NoticeFeed` | Chọn submenu khác `1` hoặc `2`: `Lựa chọn không hợp lệ.` |
| Đo đọc theo vị trí | Chọn `4`, rồi chọn `2` | In thời gian đọc 200 vị trí rải đều; việc dựng dữ liệu không nằm trong thời gian đo | Chọn submenu khác `1` hoặc `2`: `Lựa chọn không hợp lệ.` |
| Thoát | Chọn `5` | `Cảm ơn bạn đã mua sắm trên Tiki!` | Lựa chọn chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

`push` loại bỏ khoảng trắng hai đầu trước khi kiểm tra độ dài. `latest` luôn trả về list rỗng khi bảng rỗng và k hợp lệ. Các lỗi dữ liệu được báo rồi chương trình quay lại menu.

## 2. Luồng chương trình

```text
Khởi tạo bảng mẫu bằng make_feed()
Lặp:
    In menu chính, đọc lựa chọn
    Nếu 1: đọc k, lấy danh sách latest, in từng nội dung cùng thứ tự từ 1
    Nếu 2: đọc nội dung, kiểm tra độ dài, thêm vào head
    Nếu 3: đọc i, kiểm tra phạm vi 1..size, in feed.get(i - 1)
    Nếu 4:
        In menu đo
        Nếu thêm đầu: chạy bench_front với (10000, 20000, 40000)
        Nếu đọc vị trí: chạy bench_index với (2000, 4000, 8000)
        Nếu submenu sai: báo không hợp lệ
    Nếu 5: in lời chào và kết thúc
    Nếu lựa chọn chính sai: báo không hợp lệ
```

`NoticeFeed` chỉ giữ `head` và `size`. `add_first` nối node mới trước `head` và tăng `size`, không duyệt node nào. `get` duyệt từ `head` đến chỉ số cần lấy. Hàm đo đọc vị trí dựng sẵn hai cấu trúc và danh sách chỉ số trước khi bắt đầu bấm giờ.

## 3. Big-O

| Thao tác | Python `list` | Danh sách liên kết đơn | Lý do |
|---|---:|---:|---|
| Thêm vào đầu một lần | O(n) | O(1) | List phải dời n phần tử; linked list chỉ tạo node, nối `next` và đổi `head` |
| Thêm vào đầu n lần | O(n²) | O(n) | Tổng số phần tử phải dời tăng theo từng lần `insert(0, ...)`; mỗi lần `add_first` là hằng số |
| Đọc vị trí i | O(1) | O(i) | List truy cập theo offset; linked list phải đi qua i liên kết từ `head` |
| Đọc 200 vị trí rải đều | O(200), tức O(1) khi 200 cố định | O(200n), tức O(n) khi 200 cố định | Các vị trí trung bình nằm khoảng giữa danh sách nên số liên kết cần đi qua tăng theo n |

## 4. Số đo trên máy bạn

Đo trên Python 3.15.2. Thời gian là mili giây; phép thêm dùng một lượt (`number=1`), phép đọc lấy trung bình 20 lượt, mỗi lượt đọc cùng 200 vị trí (`number=20`) để giảm nhiễu ở thao tác list rất nhanh. Dữ liệu cho phép đọc được dựng ngoài phần tính giờ.

### Thêm n phần tử vào đầu

| n | list (ms) | Danh sách liên kết (ms) | Tỉ lệ khi n gấp đôi: list / linked |
|---:|---:|---:|---:|
| 10.000 | 9.594 | 1.662 | - |
| 20.000 | 37.731 | 3.040 | 3.93x / 1.83x |
| 40.000 | 151.740 | 5.952 | 4.02x / 1.96x |

Khi n gấp đôi, thời gian list tăng gần 4 lần, phù hợp với O(n²); thời gian linked list tăng gần 2 lần, phù hợp với O(n).

### Đọc 200 vị trí rải đều

| n | list (ms) | Danh sách liên kết (ms) | Tỉ lệ khi n gấp đôi: list / linked |
|---:|---:|---:|---:|
| 2.000 | 0.003 | 2.705 | - |
| 4.000 | 0.003 | 5.751 | 1.10x / 2.13x |
| 8.000 | 0.003 | 12.052 | 0.97x / 2.10x |

Thời gian list gần như không đổi (các dao động nhỏ là nhiễu đo), phù hợp với O(1) cho mỗi lần truy cập. Thời gian linked list xấp xỉ gấp đôi mỗi khi n gấp đôi, phù hợp với O(n) khi số vị trí đọc cố định.

## 5. Kết luận

Danh sách liên kết phù hợp nếu màn hình thường xuyên thêm thông báo mới ở đầu: phép thêm đầu nhanh và số đo tăng tuyến tính theo số lần thêm. Tuy nhiên, màn hình truy cập trực tiếp theo thứ tự i nên dùng Python `list`, vì đọc chỉ số là O(1), trong khi linked list phải duyệt từ đầu và chậm hơn rõ rệt khi bảng lớn. Nếu cần cả hai kiểu thao tác ở quy mô lớn, nên cân nhắc cấu trúc dữ liệu hỗ trợ cả prepend và truy cập chỉ số hiệu quả thay vì chọn linked list đơn chỉ vì thêm đầu nhanh.
