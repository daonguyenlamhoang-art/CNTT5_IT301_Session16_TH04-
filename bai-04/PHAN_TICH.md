# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự lên máy bay | Lựa chọn `"1"` (`str`) | In danh sách theo thứ tự ưu tiên dạng `1. <mã> \| <nhóm> \| ghế <ghế>`; nếu không còn ai in `Không còn khách chờ` | Bẫy 1: đúng thứ tự 3 tiêu chí (nhóm, hàng lớn trước, chữ ghế A-F). Bẫy 5: không làm đổi thứ tự check-in trong list gốc, không dùng `sort()`/`sorted()`. |
| 2. Check-in hành khách | Lựa chọn `"2"`; mã vé (`str`), nhóm (`str`), ghế (`str`) | Lưu `[mã viết hoa, nhóm chuẩn, ghế viết hoa]` vào cuối list chờ; in `Đã check-in <mã>` | Bẫy 2: viết thường hay có khoảng trắng (`vj1007`, `thường`, `25d`) vẫn nhận và lưu dạng chuẩn. Mã vé sai -> `Lỗi: Mã vé phải có dạng VJ và 4 chữ số`. Bẫy 3: trùng mã -> `Lỗi: Hành khách đã check-in: <mã>`; trùng ghế (kể cả viết thường) -> `Lỗi: Ghế <ghế> đã có người`. Nhóm sai -> `Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`. Ghế sai -> `Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`. Khi lỗi, danh sách giữ nguyên. |
| 3. Mời khách lên máy bay | Lựa chọn `"3"`; số lượng `k` (`str` đổi sang `int` từ `1` đến `n`) | Xóa `k` khách đầu theo thứ tự lên máy bay khỏi danh sách chờ; in `Mời lên máy bay: <mã>, <mã>` | Bẫy 4: `k <= 0`, `k > n`, chữ hoặc chuỗi rỗng -> `Lỗi: Số khách phải từ 1 đến <n>`. Mời hết thì danh sách chờ trống; gọi lại chức năng 1 hoặc 3 khi không còn ai thì báo `Không còn khách chờ`. |
| 4. Thoát / Nhập menu sai | Lựa chọn `"4"` hoặc chuỗi khác `1-4` (`str`) | Chọn `"4"` -> in `Còn <n> khách chờ. Tạm biệt!` rồi thoát | Nhập khác `1-4` (ví dụ `"6"`, chữ, rỗng) -> in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` và quay lại menu, không dừng chương trình. |

## 2. Luồng chương trình

Các bước chạy của `main()`:

1. Khởi tạo `passengers = make_passengers()` gồm 6 hành khách mẫu theo thứ tự check-in.
2. Lặp vô hạn (`while True`):
   - Gọi `show_menu()` để in menu 4 chức năng.
   - Đọc chuỗi lựa chọn `choice` từ người dùng (bỏ khoảng trắng hai đầu).
   - Nếu `choice == "1"`:
     - Nếu `passengers` rỗng thì in `Không còn khách chờ`.
     - Ngược lại, gọi `boarding_order(passengers)` lấy bản chép đã xếp rồi in từng dòng `<stt>. <mã> | <nhóm> | ghế <ghế>`.
   - Nếu `choice == "2"`:
     - Đọc mã vé, nhóm, ghế từ bàn phím.
     - Gọi `check_in(passengers, ticket, group, seat)` trong khối `try...except ValueError`. Hợp lệ thì in `Đã check-in <mã>`, lỗi thì in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`:
     - Nếu `passengers` rỗng thì in `Không còn khách chờ`.
     - Ngược lại đọc `k`, gọi `board(passengers, k_text)` trong `try...except ValueError`. Hợp lệ thì in `Mời lên máy bay: ` nối các mã vé bằng `", "`, lỗi thì in `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`: in `Còn <n> khách chờ. Tạm biệt!` rồi `break` thoát vòng lặp.
   - Các trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi lặp lại.

## 3. Khóa so sánh ba tiêu chí

Mỗi hành khách `[mã vé, nhóm, ghế]` cần xếp theo 3 tiêu chí theo thứ tự ưu tiên:
1. Nhóm tăng dần theo độ ưu tiên: `Hỗ trợ đặc biệt` (0) -> `SkyBoss` (1) -> `Thường` (2).
2. Cùng nhóm thì hàng ghế **giảm dần**: hàng cuối máy bay lên trước (hàng 40 trước hàng 1).
3. Cùng nhóm và cùng hàng thì chữ ghế **tăng dần**: `A` đến `F`.

Cách xử lý tiêu chí hàng giảm dần trong khi hai tiêu chí còn lại tăng dần:
- Đổi mỗi hành khách thành một tuple khóa gồm 3 thành phần: `(group_rank(nhóm), -hàng, chữ_ghế)`.
- Do đảo dấu số hàng thành `-hàng` (số âm), hàng lớn hơn sẽ có giá trị âm nhỏ hơn (ví dụ hàng `31` thành `-31` nhỏ hơn hàng `12` thành `-12`).
- Nhờ vậy cả 3 tiêu chí đều cùng chiều tăng dần. Khi so hai tuple trong Python (`key_a > key_b`), Python tự động so từng thành phần từ trái sang phải: xét hạng nhóm trước, bằng nhóm mới xét `-hàng`, bằng hàng mới xét chữ ghế (`'A' < 'B' < ... < 'F'`).

Ví dụ khóa của 6 hành khách mẫu:

| Hành khách | Khóa `(hạng, -hàng, chữ)` |
|---|---|
| `["VJ1001", "Thường", "12C"]` | `(2, -12, "C")` |
| `["VJ1002", "SkyBoss", "2A"]` | `(1, -2, "A")` |
| `["VJ1003", "Thường", "31F"]` | `(2, -31, "F")` |
| `["VJ1004", "Hỗ trợ đặc biệt", "18B"]` | `(0, -18, "B")` |
| `["VJ1005", "Thường", "31A"]` | `(2, -31, "A")` |
| `["VJ1006", "SkyBoss", "1C"]` | `(1, -1, "C")` |

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước

- B1: Tạo bản chép `result = [item[:] for item in passengers]` (chép từng hành khách để không làm đổi danh sách check-in gốc).
- B2: Cho `i` chạy từ `1` đến `len(result) - 1`:
  - B2.1: Lưu `key_item = result[i]` và tính `key_val = boarding_key(key_item)`. Đặt `j = i - 1`.
  - B2.2: Trong khi `j >= 0` và `boarding_key(result[j]) > key_val`:
    - Dịch `result[j]` sang phải một ô: `result[j + 1] = result[j]`.
    - Giảm `j = j - 1`.
  - B2.3: Đặt `key_item` vào ô trống: `result[j + 1] = key_item`.
- B3: Trả về `result`.

### Lưu đồ

```text
[Bắt đầu]
    |
    v
[Chép từng hành khách sang result; i = 1]
    |
    v
< i < len(result) ? > --(Sai)--> [Trả về result] --> [Kết thúc]
    | (Đúng)
    v
[key_item = result[i]; key_val = boarding_key(key_item); j = i - 1]
    |
    v
< j >= 0 và boarding_key(result[j]) > key_val ? > --(Sai)--> [result[j + 1] = key_item]
    | (Đúng)                                                            |
    v                                                                   v
[result[j + 1] = result[j]; j = j - 1]                             [i = i + 1]
    |                                                                   |
    +--> (quay lại điều kiện while)                                     +--> (quay lại < i < len(result) ? >)
```

### Chạy tay trên 6 khách mẫu

Ban đầu `result` theo thứ tự check-in:
`[VJ1001(Thường,12C), VJ1002(SkyBoss,2A), VJ1003(Thường,31F), VJ1004(HTĐB,18B), VJ1005(Thường,31A), VJ1006(SkyBoss,1C)]`

- Lượt 1 (`i = 1`, `key = VJ1002`, khóa `(1, -2, "A")`):
  So với `VJ1001 (2, -12, "C")`: lớn hơn nên dịch `VJ1001` sang ô 1, `j = -1` dừng, chèn `VJ1002` vào ô 0.
  List sau lượt 1: `[VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006]`
- Lượt 2 (`i = 2`, `key = VJ1003`, khóa `(2, -31, "F")`):
  Dịch `VJ1001 (2, -12, "C")` sang ô 2 (vì `-12 > -31`); gặp `VJ1002 (1, -2, "A")` nhỏ hơn nên dừng, chèn `VJ1003` vào ô 1.
  List sau lượt 2: `[VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006]`
- Lượt 3 (`i = 3`, `key = VJ1004`, khóa `(0, -18, "B")`):
  Hạng 0 nhỏ hơn cả 3 khách đứng trước nên dịch lần lượt `VJ1001`, `VJ1003`, `VJ1002` sang phải 1 ô, `j = -1` dừng, chèn `VJ1004` vào ô 0.
  List sau lượt 3: `[VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006]`
- Lượt 4 (`i = 4`, `key = VJ1005`, khóa `(2, -31, "A")`):
  Dịch `VJ1001 (2, -12, "C")` sang ô 4; tiếp tục dịch `VJ1003 (2, -31, "F")` sang ô 3 (cùng nhóm, cùng hàng 31 nhưng `"F" > "A"`); gặp `VJ1002 (1, -2, "A")` nhỏ hơn nên dừng, chèn `VJ1005` vào ô 2.
  List sau lượt 4: `[VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006]`
- Lượt 5 (`i = 5`, `key = VJ1006`, khóa `(1, -1, "C")`):
  Dịch lần lượt `VJ1001`, `VJ1003`, `VJ1005` (đều nhóm 2) sang phải; gặp `VJ1002 (1, -2, "A")` có `-2 < -1` (hàng 2 lên trước hàng 1) nên dừng, chèn `VJ1006` vào ô 2.
  List sau lượt 5: `[VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]`

Kết quả cuối đúng thứ tự: `VJ1004 (HTĐB 18B)` -> `VJ1002 (SkyBoss 2A)` -> `VJ1006 (SkyBoss 1C)` -> `VJ1005 (Thường 31A)` -> `VJ1003 (Thường 31F)` -> `VJ1001 (Thường 12C)`, còn `passengers` gốc giữ nguyên thứ tự check-in ban đầu.
