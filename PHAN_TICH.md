# Phân tích và thiết kế: hợp nhất đơn flash sale Shopee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hai máy chủ | Không nhập; lấy hai list từ `make_servers()` | In lần lượt máy chủ A và B; mỗi đơn gồm thời điểm, mã, số lượng | Hai máy chủ rỗng thì chỉ hiện tiêu đề, không lỗi |
| 2. Chọn giải pháp | Chuỗi `"1"` hoặc `"2"` | Cập nhật giải pháp đang dùng và in `Đang dùng giải pháp ...` | Giá trị khác: `Lỗi: Giải pháp phải là 1 hoặc 2`; tiếp tục menu |
| 3. Xem đơn hợp nhất | Không nhập | In danh sách theo thời điểm và số phép so sánh | Một máy chủ rỗng vẫn trả list mới; hai máy chủ rỗng trả list rỗng |
| 4. Phân bổ hàng | Số hàng kho dạng chuỗi, số nguyên 1–100000 | In số sản phẩm mỗi đơn nhận và tổng số đơn được giao | Hết hàng giữa đơn: đơn đó nhận phần còn lại; đơn sau không được giao. Sai/ngoài miền: `Lỗi: Số hàng phải là số nguyên từ 1 đến 100000` |
| 5. Đo so sánh | Không nhập; kích thước mặc định 2000, 4000, 8000 | In thời gian (ms) và số phép so sánh của hai giải pháp | Dùng dữ liệu giả có thứ tự tăng dần; không dùng `sort()`/`sorted()` |
| 6. Thoát | Không nhập | In `Tạm biệt!` và kết thúc | Lựa chọn menu khác 1–6: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Gọi `make_servers()` để tạo hai danh sách đơn đã xếp.
2. Đặt giải pháp mặc định là 2.
3. Hiển thị menu và đọc lựa chọn.
4. Tùy lựa chọn:
   - `1`: in hai danh sách gốc.
   - `2`: đọc mã giải pháp, kiểm tra bằng `choose()`, chỉ cập nhật khi hợp lệ.
   - `3`: gọi hàm hợp nhất đang chọn, in danh sách và số phép so sánh.
   - `4`: hợp nhất, kiểm tra số hàng bằng `allocate()`, giao hàng lần lượt.
   - `5`: gọi `benchmark()` và in bảng đo.
   - `6`: kết thúc.
5. Nếu thao tác nhập liệu sai, in thông báo lỗi và quay lại menu, không làm dừng chương trình.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

### Giải pháp 1 — Nối rồi Merge sort

- Tạo list mới bằng cách nối `server_a` trước `server_b`.
- Dùng Merge sort tự viết để xếp theo trường thời điểm `row[0]`.
- Khi hai thời điểm bằng nhau, bước trộn lấy phần tử bên trái trước. Vì danh sách nối đặt A trước B và Merge sort ổn định, thứ tự A trước B được giữ.
- Độ phức tạp thời gian: \(O(n\log n)\); bộ nhớ phụ: \(O(n)\).

Mã giả:

```text
rows = copy(A) + copy(B)
merge_sort(rows):
    nếu độ dài <= 1: trả bản sao
    chia thành left và right
    left = merge_sort(left)
    right = merge_sort(right)
    trộn:
        so thời điểm đầu hai bên
        nếu left.time <= right.time: lấy left
        ngược lại: lấy right
    nối phần còn lại
trả list đã xếp và số lần so sánh
```

### Giải pháp 2 — Trộn hai danh sách đã xếp

- Vì A và B đã được xếp sẵn, chỉ cần hai chỉ số `i`, `j`.
- So sánh thời điểm ở đầu hai danh sách; lấy đơn sớm hơn.
- Dùng `<=` để ưu tiên A nếu hai thời điểm bằng nhau.
- Khi một bên hết, nối phần còn lại của bên kia, không cần so sánh thêm.
- Độ phức tạp thời gian: \(O(n)\); bộ nhớ cho list kết quả: \(O(n)\).

Mã giả:

```text
i = 0, j = 0, result = []
trong khi i còn trong A và j còn trong B:
    tăng số phép so sánh
    nếu A[i].time <= B[j].time:
        thêm A[i], tăng i
    ngược lại:
        thêm B[j], tăng j
nối phần còn lại của A và B
trả result và số phép so sánh
```

### Hình trộn 8 đơn mẫu

```text
A: 01(SP10001) -> 03(SP10004) -> 03(SP10005) -> 07(SP10008)
B: 02(SP10002) -> 03(SP10003) -> 05(SP10006) -> 06(SP10007)

Kết quả:
01(SP10001) -> 02(SP10002) -> 03(SP10004) -> 03(SP10005)
-> 03(SP10003) -> 05(SP10006) -> 06(SP10007) -> 07(SP10008)
```

## 4. Số phép so sánh; tính ổn định của giải pháp 1

Với 8 đơn mẫu:

- Giải pháp 1: **15** phép so sánh thời điểm trong các lượt trộn Merge sort.
- Giải pháp 2: **7** phép so sánh thời điểm khi hai danh sách còn phần tử. Sau phép so sánh thứ 7, một máy chủ hết đơn nên phần còn lại được nối thẳng.
- Hai giải pháp cho cùng thứ tự kết quả.
- Giải pháp 1 giữ được quy tắc cùng thời điểm thì A trước vì nối A trước B, đồng thời phép trộn ổn định (`<=` chọn phần tử bên trái khi bằng nhau). Do đó thứ tự tương đối ban đầu không bị đảo.
- Giải pháp 2 ưu tiên A trực tiếp bằng điều kiện `server_a[i][0] <= server_b[j][0]`.

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | Chậm hơn do phải xếp lại toàn bộ | Nhanh hơn, chỉ duyệt hai list một lần |
| Bộ nhớ | Cần list nối và các list tạm khi Merge sort | Chỉ cần list kết quả |
| Độ dễ đọc | Có bước chia và trộn đệ quy, nhiều thao tác hơn | Luồng hai chỉ số đơn giản |
| Dễ bảo trì | Phù hợp khi cần sắp xếp dữ liệu chưa có thứ tự; phải giữ tính ổn định | Dễ sửa khi đầu vào luôn là hai danh sách đã xếp |
| Phù hợp bối cảnh | Không tận dụng được việc từng máy chủ đã xếp sẵn | Phù hợp nhất vì mỗi máy chủ đã xếp theo thời điểm |

### Số đo thực nghiệm

Chạy `benchmark()` trên máy thực hiện bài, mỗi `n` là tổng số đơn của hai máy chủ (chia đều), thời gian đo một lượt bằng `timeit`. Kết quả minh họa lần chạy:

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) | So sánh 1 | So sánh 2 |
|---:|---:|---:|---:|---:|
| 2000 | 3.3 | 0.3 | 11795 | 1931 |
| 4000 | 4.8 | 1.0 | 25699 | 3971 |
| 8000 | 11.6 | 1.3 | 55451 | 7995 |

Thời gian có thể thay đổi theo máy và tải hệ thống; số phép so sánh của cùng bộ dữ liệu là ổn định.

**Phiên bản Python, máy đo:** Python chạy trong môi trường kiểm thử của bài; thời gian trên là một lần chạy trong môi trường hiện tại. Khi nộp, có thể chạy lại `python --version` và `python main.py` trên máy cá nhân để ghi chính xác phiên bản Python và số đo tại máy đó.

## 6. Lựa chọn

Chọn **giải pháp 2** làm mặc định vì dữ liệu đầu vào từ hai máy chủ đã được xếp theo thời điểm. Giải pháp 2 đạt \(O(n)\), ít phép so sánh hơn và không làm lại công việc đã có. Với 200.000 đơn, cách trộn tuyến tính đáp ứng yêu cầu thời gian tốt hơn.

Giải pháp 1 vẫn hữu ích khi dữ liệu đầu vào chưa được xếp, hoặc khi cần hợp nhất các nguồn dữ liệu không bảo đảm thứ tự. Khi đó cần xếp lại trước khi phân bổ hàng; Merge sort ổn định giúp giữ quy tắc ưu tiên dữ liệu A khi thời điểm bằng nhau.
