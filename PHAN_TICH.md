# Phân tích và thiết kế: tốc độ bốc dỡ Gemadept

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem hàng chờ** | Chọn `"1"` (`str`). | Từng dòng `<mã> \| <số container> container`. | — |
| **2. Thêm tàu** | Chọn `"2"`, nhập mã tàu và số container (`str`). | `Đã thêm <MÃ>` (chuẩn hóa chữ hoa). | `Lỗi: Mã tàu phải có dạng GMD và 2 chữ số`, `Lỗi: Mã tàu đã có: <MÃ>`, `Lỗi: Số container phải là số nguyên từ 1 đến 5000`. |
| **3. Chọn giải pháp** | Chọn `"3"`, nhập `"1"` hoặc `"2"` (`str`). | `Đang dùng giải pháp <1/2>`. | `Lỗi: Giải pháp phải là 1 hoặc 2`. |
| **4. Tìm tốc độ nhỏ nhất** | Chọn `"4"`, nhập số giờ (`str`). | `Tốc độ nhỏ nhất: <s> container/giờ, tổng <used>/<hours> giờ` và `Giải pháp <g>: <c> lần kiểm tra`. | `Lỗi: Số giờ phải là số nguyên từ 1 đến 10000`, `Lỗi: Chưa có tàu nào`, `Lỗi: Không thể xong <n> tàu trong <h> giờ`. |
| **5. Đo so sánh** | Chọn `"5"` (`str`). | Bảng 5 cột `n \| giải pháp 1 (ms) \| giải pháp 2 (ms) \| kiểm tra 1 \| kiểm tra 2` với `n = 100, 200, 400`. | — |
| **6. Thoát & Menu sai** | Chọn `"6"` hoặc ngoài `1..6`. | `Tạm biệt!` và thoát vòng lặp. | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`. |

## 2. Luồng chương trình

1. Khởi tạo `ships = make_ships()`, mặc định `solution_id = "2"`, `solver = choose("2")`.
2. Vòng lặp `while True`: in menu, đọc `choice`, rẽ nhánh bằng `match choice:`:
   - `case "1":` in từng tàu trong `ships`.
   - `case "2":` đọc mã tàu và số container, gọi `add_ship` trong `try...except ValueError`.
   - `case "3":` in menu phụ 1–2, gọi `choose(sub)` trong `try...except ValueError`.
   - `case "4":` đọc số giờ, gọi `check_hours` rồi `solver(ships, hours)` trong `try...except ValueError`.
   - `case "5":` gọi `benchmark()` và in bảng 5 cột.
   - `case "6":` in `Tạm biệt!` rồi `break`.
   - `case _:` in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`.

## 3. Hai giải pháp: ý tưởng, tính đơn điệu, mã giả

- **Tính đơn điệu của bài toán:** Tốc độ bốc dỡ `s` càng **lớn**, số giờ cần dùng `hours_needed(ships, s)` càng **nhỏ hoặc bằng**. Do đó dãy kết quả `"kịp / không kịp"` có dạng `[Sai, Sai, ..., Sai, Đúng, Đúng, ..., Đúng]`. Ta cần tìm vị trí **`Đúng` đầu tiên**.
- **Giải pháp 1 (`min_speed_v1` — Thử lần lượt):**
  ```text
  speed = 1; checks = 0
  lặp mãi:
      checks += 1
      nếu hours_needed(ships, speed) <= hours: trả (speed, checks)
      speed += 1
  ```
- **Giải pháp 2 (`min_speed_v2` — Tìm nhị phân trên đáp án):**
  ```text
  lo = 1; hi = max(container); checks = 0
  trong khi lo < hi:
      mid = (lo + hi) // 2; checks += 1
      nếu hours_needed(ships, mid) <= hours: hi = mid
      ngược lại: lo = mid + 1
  trả (lo, checks)
  ```

## 4. Giải pháp 2: bất biến, chạy tay 20 giờ

- **Bất biến:** Sau mỗi vòng lặp, tốc độ nhỏ nhất còn kịp luôn nằm trong đoạn đóng **`[lo, hi]`**.
- **Chạy tay trên 5 tàu mẫu `[340, 125, 610, 90, 455]` với `hours = 20`:**
  Ban đầu: `lo = 1`, `hi = 610`.

| Vòng | `lo` | `hi` | `mid` | `hours_needed(mid)` | `<= 20?` | Cập nhật |
|---|---|---|---|---|---|---|
| 1 | `1` | `610` | `305` | `2+1+2+1+2 = 8` | Đúng | `hi = 305` |
| 2 | `1` | `305` | `153` | `3+1+4+1+3 = 12` | Đúng | `hi = 153` |
| 3 | `1` | `153` | `77` | `5+2+8+2+6 = 23` | Sai | `lo = 78` |
| 4 | `78` | `153` | `115` | `3+2+6+1+4 = 16` | Đúng | `hi = 115` |
| 5 | `78` | `115` | `96` | `4+2+7+1+5 = 19` | Đúng | `hi = 96` |
| 6 | `78` | `96` | `87` | `4+2+8+2+6 = 22` | Sai | `lo = 88` |
| 7 | `88` | `96` | `92` | `4+2+7+1+5 = 19` | Đúng | `hi = 92` |
| 8 | `88` | `92` | `90` | `4+2+7+1+6 = 20` | Đúng | `hi = 90` |
| 9 | `88` | `90` | `89` | `4+2+7+2+6 = 21` | Sai | `lo = 90` |
| Dừng | `90` | `90` | — | — | — | Trả **`(90, 9)`** |

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 (`min_speed_v1`) | Giải pháp 2 (`min_speed_v2`) |
|---|---|---|
| **Tốc độ (Big-O)** | $O(M \cdot n)$ với $M = \max(\text{container})$ | **$O(n \log M)$** (tối đa `13` lần kiểm tra với $M = 5000$) |
| **Bộ nhớ phụ** | $O(1)$ | $O(1)$ |
| **Độ dễ đọc** | Rất ngắn, dễ hiểu | Ngắn gọn, cần nắm chắc bất biến `[lo, hi]` |
| **Dễ bảo trì** | Dễ | Dễ |
| **Phù hợp bối cảnh** | Chậm khi số container lớn | Rất phù hợp cho cảng lớn (`100.000` tàu < `3s`) |

Phiên bản Python, máy đo: Ubuntu Linux (`python3 --version`). *(Chạy chức năng 5 để điền số đo ms thực tế).*

## 6. Lựa chọn

Chọn **Giải pháp 2 (`min_speed_v2`)** vì tận dụng được tính đơn điệu của `hours_needed` để thu hẹp không gian tìm kiếm theo lũy thừa hai; dù có `100.000` tàu và giới hạn `5.000` container/tàu cũng chỉ gọi `hours_needed` tối đa `13` lần.