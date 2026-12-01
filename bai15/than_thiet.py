import time


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, đã chuẩn hóa và xếp tăng dần.
    Giữ cách đếm bằng count(). Không sửa list buyers.
    Độ phức tạp: thời gian O(n^2), bộ nhớ phụ O(n).
    """
    normalized = [b.strip().upper() for b in buyers]

    result = []
    for b in normalized:
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp nhanh hơn: chuẩn hóa, sắp xếp rồi đếm từng nhóm liên tiếp.
    Không dùng set, dict, collections; không sửa list buyers.
    Độ phức tạp: thời gian O(n log n), bộ nhớ phụ O(n).
    """
    if not buyers:
        return []

    normalized = [b.strip().upper() for b in buyers]
    normalized.sort()

    result = []
    current_buyer = normalized[0]
    count = 1

    for i in range(1, len(normalized)):
        if normalized[i] == current_buyer:
            count += 1
        else:
            if count >= min_orders:
                result.append(current_buyer)
            current_buyer = normalized[i]
            count = 1

    if count >= min_orders:
        result.append(current_buyer)

    return result


if __name__ == "__main__":
    test_cases = [
        ("Ngưỡng đúng bằng min_orders", ["KH01", "KH01", "KH02"], 2, ["KH01"]),
        ("Chữ hoa / chữ thường", ["KH01", "kh01", "Kh01"], 2, ["KH01"]),
        ("Thừa khoảng trắng", [" KH01", "KH01 ", "KH01"], 2, ["KH01"]),
        ("Thứ tự không theo mã", ["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2, ["KH02", "KH09"]),
        ("Kết hợp đề bài", ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2, ["KH01", "KH03"]),
        ("Danh sách rỗng", [], 2, []),
    ]

    for name, data, k, expected in test_cases:
        original = data[:]
        res_slow = loyal_customers(data, k)
        res_fast = loyal_customers_fast(data, k)
        assert data == original, "Không được sửa list đầu vào!"
        print(f"{name}:")
        print(f"  Mong đợi : {expected}")
        print(f"  count()  : {res_slow} -> {'ĐÚNG' if res_slow == expected else 'SAI'}")
        print(f"  fast()   : {res_fast} -> {'ĐÚNG' if res_fast == expected else 'SAI'}")

    big_buyers = [f"KH{i:05d}" for i in range(25000)] * 2

    t0 = time.perf_counter()
    fast_res = loyal_customers_fast(big_buyers, 2)
    t1 = time.perf_counter()
    print(f"\n50.000 đơn - loyal_customers_fast: {len(fast_res)} khách trong {t1 - t0:.4f} giây")

    t2 = time.perf_counter()
    slow_res = loyal_customers(big_buyers, 2)
    t3 = time.perf_counter()
    print(f"50.000 đơn - loyal_customers     : {len(slow_res)} khách trong {t3 - t2:.4f} giây")