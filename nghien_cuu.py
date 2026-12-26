
"""Nghiên cứu sorted(key=...) và so sánh hiệu năng."""

import random
import timeit

from bo_loc import CRITERIA, sort_products


def sorted_products(products, criteria):
    """Sắp xếp bằng sorted() với key là tuple."""

    def make_key(product):
        key = []

        for criterion in criteria:
            field, direction = CRITERIA[criterion]
            value = product[field]

            if direction == -1:
                value = -value

            key.append(value)

        # Mã sản phẩm tăng dần khi các tiêu chí bằng nhau.
        key.append(product["code"])

        return tuple(key)

    return [
        product["code"]
        for product in sorted(products, key=make_key)
    ]


def main():
    rng = random.Random(17)

    products = [
        {
            "code": "SP%04d" % i,
            "price": rng.randint(1, 50) * 10,
            "rating": rng.randint(30, 50) / 10,
            "sold": rng.randint(0, 999)
        }
        for i in range(2000)
    ]

    criteria = ["giá tăng", "đánh giá giảm", "bán chạy"]

    # Kiểm tra kết quả của hai cách.
    result_custom = sort_products(products, criteria)
    result_sorted = sorted_products(products, criteria)

    print("Hai kết quả giống nhau:", result_custom == result_sorted)

    # Đo thời gian trung bình 10 lần chạy.
    custom_time = timeit.timeit(
        lambda: sort_products(products, criteria),
        number=10
    ) / 10

    sorted_time = timeit.timeit(
        lambda: sorted_products(products, criteria),
        number=10
    ) / 10

    print(f"Insertion Sort tự viết: {custom_time * 1000:.4f} ms")
    print(f"sorted(key=...):        {sorted_time * 1000:.4f} ms")


if __name__ == "__main__":
    main()
