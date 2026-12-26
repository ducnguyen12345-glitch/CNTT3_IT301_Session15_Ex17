"""Bộ lọc sắp xếp nhiều tiêu chí trên trang tìm kiếm Lazada."""

CRITERIA = {"giá tăng": ("price", 1), "giá giảm": ("price", -1),
            "đánh giá giảm": ("rating", -1), "bán chạy": ("sold", -1)}
FIELDS = ("code", "price", "rating", "sold")


def check_criteria(criteria):
    """Trả về (list tiêu chí đã bỏ trùng, giữ thứ tự, chuẩn hóa chữ thường; dòng lỗi hoặc None)."""
    result = []

    for item in criteria:
        normalized = item.strip().lower()

        if normalized not in CRITERIA:
            return [], f"Tiêu chí không hợp lệ: {item}"

        if normalized not in result:
            result.append(normalized)

    return result, None

def comes_before(a, b, criteria):
    """Kiểm tra sản phẩm a có đứng trước sản phẩm b hay không."""

    for criterion in criteria:
        field, direction = CRITERIA[criterion]

        if a[field] != b[field]:
            if direction == 1:
                return a[field] < b[field]
            else:
                return a[field] > b[field]

    return a["code"] < b["code"]

def sort_products(products, criteria):
    """List dòng kết quả: mã sản phẩm theo thứ tự lọc, rồi các dòng "Bỏ qua ..."; tiêu chí sai thì một dòng lỗi."""
    criteria, error = check_criteria(criteria)

    if error:
        return [error]

    valid_products = []
    skipped = []

    for product in products:
        missing_field = None

        for field in FIELDS:
            if field not in product:
                missing_field = field
                break

        if missing_field:
            code = product.get("code", "không rõ")
            skipped.append(f"Bỏ qua {code}: thiếu trường {missing_field}")
        else:
            valid_products.append(product)

    for i in range(1, len(valid_products)):
        current = valid_products[i]
        j = i - 1

        while j >= 0 and comes_before(current, valid_products[j], criteria):
            valid_products[j + 1] = valid_products[j]
            j -= 1

        valid_products[j + 1] = current

    result = []

    for product in valid_products:
        result.append(product["code"])

    return result + skipped


if __name__ == "__main__":
    products = [
        {"code": "SP301", "price": 199, "rating": 4.5, "sold": 120},
        {"code": "SP302", "price": 149, "rating": 4.8, "sold": 80},
        {"code": "SP303", "price": 199, "rating": 4.9, "sold": 45},
        {"code": "SP304", "price": 149, "rating": 4.8, "sold": 300},
        {"code": "SP305", "price": 99, "rating": 4.1},
        {"code": "SP306", "price": 199, "rating": 4.5, "sold": 120},
    ]
    print(sort_products(products, ["giá tăng", "đánh giá giảm"]))
    print(sort_products(products, ["Bán chạy ", "giá tăng", "bán chạy"]))
    print(sort_products(products, []))
    print(sort_products(products, ["giá tăng", "mới nhất"]))
