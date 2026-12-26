# Phân tích và thiết kế: bộ lọc sắp xếp nhiều tiêu chí

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `check_criteria` | `criteria`: list chuỗi | `(list tiêu chí đã chuẩn hóa, None)` | Tiêu chí sai: `([], "Tiêu chí không hợp lệ: ...")` |
| `sort_products` | `products`: list dict; `criteria`: list chuỗi | List mã sản phẩm đã sắp xếp và thông báo bỏ qua | Tiêu chí sai: list chứa một dòng thông báo lỗi |

## 2. Hàm so sánh theo list tiêu chí: giải thuật và lưu đồ

**Hàm `comes_before(a, b, criteria)`:**

1. Duyệt từng tiêu chí theo thứ tự ưu tiên.
2. Lấy trường dữ liệu và chiều sắp xếp tương ứng.
3. Nếu hai giá trị khác nhau, quyết định sản phẩm đứng trước theo chiều tăng hoặc giảm.
4. Nếu bằng nhau, chuyển sang tiêu chí tiếp theo.
5. Nếu bằng nhau ở tất cả tiêu chí, mã sản phẩm nhỏ hơn đứng trước.

**Lưu đồ:**

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Duyệt tiêu chí]
    B --> C{Còn tiêu chí?}
    C -- Có --> D[So sánh giá trị]
    D --> E{Khác nhau?}
    E -- Có --> F[Trả về kết quả theo chiều sắp xếp]
    E -- Không --> B
    C -- Không --> G[So sánh mã sản phẩm]
    G --> H([Kết thúc])
```

Không nên sắp xếp riêng từng tiêu chí vì lần sắp xếp sau có thể làm thay đổi thứ tự của lần trước. Cần kết hợp tất cả tiêu chí trong cùng một hàm so sánh.

## 3. Chọn thuật toán và chạy tay

**Thuật toán: Insertion Sort**

Lý do: Dễ triển khai, kết hợp được với hàm so sánh nhiều tiêu chí và không cần dùng `sort()` hoặc `sorted()`.

**Các bước:**
1. Kiểm tra và chuẩn hóa tiêu chí.
2. Loại sản phẩm thiếu trường dữ liệu.
3. Duyệt từng sản phẩm từ vị trí thứ hai.
4. So sánh với các sản phẩm đứng trước bằng `comes_before`.
5. Dịch chuyển và chèn sản phẩm vào đúng vị trí.

**Chạy tay với `giá tăng`, `đánh giá giảm`:**

Danh sách ban đầu sau khi bỏ SP305:

`[SP301, SP302, SP303, SP304, SP306]`

| Lượt | Sản phẩm | Danh sách sau lượt |
|---|---|---|
| 1 | SP302 | `[SP302, SP301, SP303, SP304, SP306]` |
| 2 | SP303 | `[SP302, SP303, SP301, SP304, SP306]` |
| 3 | SP304 | `[SP302, SP304, SP303, SP301, SP306]` |
| 4 | SP306 | `[SP302, SP304, SP303, SP301, SP306]` |

Kết quả: `[SP302, SP304, SP303, SP301, SP306]`.

## 4. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `["giá tăng", "đánh giá giảm"]` | SP302, SP304, SP303, SP301, SP306; bỏ qua SP305 | Khớp |
| `["Bán chạy ", "giá tăng", "bán chạy"]` | SP304, SP301, SP306, SP302, SP303; bỏ qua SP305 | Khớp |
| `[]` | SP301, SP302, SP303, SP304, SP306; bỏ qua SP305 | Khớp |
| `["giá tăng", "mới nhất"]` | `["Tiêu chí không hợp lệ: mới nhất"]` | Khớp |
| Hai sản phẩm bằng nhau ở mọi tiêu chí | Mã nhỏ hơn đứng trước | Khớp |
| SP305 thiếu `sold` | `Bỏ qua SP305: thiếu trường sold` | Khớp |
| 2.000 sản phẩm, 3 tiêu chí | Đúng thứ tự, chạy dưới 4 giây | Kiểm tra bằng pytest |
| 5 test theo đề bài | Đúng kết quả, không sửa dữ liệu, xử lý đủ các bẫy | Đạt

**Kết quả chạy thử theo đề bài:**

```text
['SP302', 'SP304', 'SP303', 'SP301', 'SP306', 'Bỏ qua SP305: thiếu trường sold']
['SP304', 'SP301', 'SP306', 'SP302', 'SP303', 'Bỏ qua SP305: thiếu trường sold']
['SP301', 'SP302', 'SP303', 'SP304', 'SP306', 'Bỏ qua SP305: thiếu trường sold']
['Tiêu chí không hợp lệ: mới nhất']
```

## 5. Độ phức tạp

Gọi `n` là số sản phẩm, `c` là số tiêu chí.

| Trường hợp | Độ phức tạp thời gian |
|---|---|
| Tốt nhất | O(n × c) |
| Xấu nhất | O(n² × c) |
| Bộ nhớ phụ | O(n) |

Mỗi lần so sánh hai sản phẩm có thể kiểm tra tối đa `c` tiêu chí. Insertion Sort có thể phải dịch chuyển tối đa n sản phẩm trong mỗi lượt.

## 6. Nghiên cứu mở rộng: sorted với key và reverse

**Tham số `key`:** Nhận một hàm để tạo giá trị dùng so sánh. Có thể dùng tuple để sắp xếp nhiều tiêu chí:

```python
key = (
    p["price"],
    -p["rating"],
    -p["sold"],
    p["code"]
)
```

Python so sánh tuple từ trái sang phải, nên:
- `price`: tăng dần.
- `-rating`: giảm dần.
- `-sold`: giảm dần.
- `code`: tăng dần.

**Tham số `reverse`:**
- `False`: tăng dần.
- `True`: giảm dần.

Không dùng `reverse=True` cho tuple trên vì nó đảo chiều tất cả tiêu chí.

Dùng số âm không áp dụng trực tiếp cho chuỗi như `code`, vì chuỗi không hỗ trợ phép toán lấy số âm.

**Kết luận gửi nhóm:**
- Dùng `sorted(key=...)` khi cần sắp xếp nhanh, ngắn gọn và có thể biểu diễn tiêu chí bằng key.
- Dùng thuật toán tự viết khi cần tự triển khai hoặc kiểm soát cách so sánh.

**Nguồn đã đọc:**
- https://docs.python.org/3.12/library/functions.html#sorted
- https://docs.python.org/3/howto/sorting.html