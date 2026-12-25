# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output


| Chức năng           | Dữ liệu nhập (kiểu)                          | Kết quả in ra khi hợp lệ                                                                               | Thông báo trong các bẫy                                                                                                                                                          |
| --------------------- | ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1. Tạo đơn         | Số điện thoại (str), danh sách thuốc (str) | Tạo đơn mới, mã đơn tăng dần DT0001, DT0002...                                                   | Số điện thoại sai: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; thuốc sai: Dòng thuốc sai dạng: <phần sai>; thuốc trùng: Thuốc lặp trong đơn: <MÃ> |
| 2.1. Danh sách đơn | Lựa chọn phụ (str/int), sdt (str)             | In các mã đơn của khách theo thứ tự tạo hoặc In mã thuốc và tổng số lượng mua nhiều nhấ | Khách <số> chưa có đơn                                                                                                                                                         |
| 3. Hủy đơn         | Mã đơn (str)                                  | Hủy đơn và cập nhật dữ liệu trong hai dict                                                         | Không có đơn <MÃ>                                                                                                                                                               |
| 4. Thoát             | Lựa chọn menu (str/int)                        | Kết thúc chương trình                                                                                 | Lựa chọn menu không hợp lệ: thông báo lỗi và quay lại menu chính                                                                                                          |

## 2. Luồng chương trình

- Hiển thị menu chính

**1. Tạo đơn:**

1. Nhập và kiểm tra số điện thoại
2. Nhập danh sách thuốc, kiểm tra định dạng, số lượng và thuốc trùng bằng set
3. Nếu dữ liệu lỗi, thông báo và không tạo mã đơn
4. Nếu hợp lệ, tạo mã đơn, thêm vào orders và by_phone bằng setdefault()

**2. Tra cứu:**

1. Tìm số điện thoại trong by_phone
2. Nếu không có đơn, thông báo lỗi
3. Nếu chọn 1, in danh sách mã đơn
4. Nếu chọn 2, cộng số lượng từng thuốc và tìm thuốc mua nhiều nhất

**3. Hủy đơn:**

1. Kiểm tra mã đơn trong orders
2. Nếu không tồn tại, thông báo lỗi
3. Nếu tồn tại, xóa đơn khỏi orders và mã đơn khỏi by_phone
4. Nếu khách không còn đơn, xóa số điện thoại khỏi by_phone

**4. Thoát:** Kết thúc vòng lặp menu

## 3. Hai dict sau từng thao tác


| Thao tác              | orders                       | by_phone                                               |
| ---------------------- | ---------------------------- | ------------------------------------------------------ |
| Khởi tạo             | `DT0001, DT0002, DT0003`     | `0912345678: [DT0001, DT0003]`; `0987654321: [DT0002]` |
| Tra cứu               | Không đổi                 | Không đổi                                           |
| Tạo đơn lỗi        | Không đổi                 | Không đổi                                           |
| Tạo đơn hợp lệ    | Thêm`DT0004`                | Thêm`DT0004` vào danh sách khách                   |
| Hủy`DT0001`           | Xóa`DT0001`                 | Xóa`DT0001` khỏi danh sách khách                   |
| Hủy hết đơn khách | Xóa các đơn tương ứng | Xóa số điện thoại khỏi dict                      |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

**Thời điểm tạo mã:** Chỉ tạo mã sau khi kiểm tra toàn bộ dữ liệu hợp lệ, đơn lỗi sẽ ko làm mã đơn nhảy số

**Độ phức tạp:**

- Duyệt list toàn bộ đơn: O(N)
- Tra số điện thoại bằng by_phone: O(1) trung bình vì áp dụng mảng băm
- Lấy và duyệt đơn của khách: O(N)
