"""Hợp nhất đơn flash sale từ hai máy chủ của Shopee: hai giải pháp cùng kết quả, đổi giải pháp, đo so sánh."""
import random
import timeit


def make_servers():
    """Có sẵn. Dữ liệu mẫu: hai máy chủ, mỗi máy chủ là list (thời điểm, mã đơn, số lượng) đã xếp theo thời điểm."""
    server_a = [("10:00:01", "SP10001", 2), ("10:00:03", "SP10004", 1), ("10:00:03", "SP10005", 3), ("10:00:07", "SP10008", 1)]
    server_b = [("10:00:02", "SP10002", 1), ("10:00:03", "SP10003", 2), ("10:00:05", "SP10006", 2), ("10:00:06", "SP10007", 1)]
    return server_a, server_b


def merge_v1(server_a, server_b):
    """Nối A trước rồi Merge sort ổn định; trả list mới và số lần so thời điểm."""
    rows = list(server_a) + list(server_b)
    comparisons = 0

    def merge_sort(items):
        nonlocal comparisons
        if len(items) <= 1:
            return items[:]
        middle = len(items) // 2
        left = merge_sort(items[:middle])
        right = merge_sort(items[middle:])
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            comparisons += 1
            # Lấy bên trái khi bằng nhau để giữ tính ổn định.
            if left[i][0] <= right[j][0]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    return merge_sort(rows), comparisons


def merge_v2(server_a, server_b):
    """Trộn trực tiếp hai danh sách đã xếp, không xếp lại."""
    result = []
    i = j = comparisons = 0
    while i < len(server_a) and j < len(server_b):
        comparisons += 1
        if server_a[i][0] <= server_b[j][0]:
            result.append(server_a[i])
            i += 1
        else:
            result.append(server_b[j])
            j += 1
    result.extend(server_a[i:])
    result.extend(server_b[j:])
    return result, comparisons


def choose(which):
    """Trả hàm hợp nhất của giải pháp which ("1" hoặc "2")."""
    which = str(which).strip()
    if which == "1":
        return merge_v1
    if which == "2":
        return merge_v2
    raise ValueError("Giải pháp phải là 1 hoặc 2")


def allocate(merged, stock_text):
    """Phân bổ hàng theo thứ tự đơn; chỉ trả các đơn được giao."""
    try:
        stock = int(str(stock_text).strip())
    except (ValueError, TypeError):
        raise ValueError("Số hàng phải là số nguyên từ 1 đến 100000")
    if stock < 1 or stock > 100000:
        raise ValueError("Số hàng phải là số nguyên từ 1 đến 100000")

    result = []
    for _, code, quantity in merged:
        if stock <= 0:
            break
        received = min(quantity, stock)
        result.append((code, received))
        stock -= received
    return result


def benchmark(sizes=(2000, 4000, 8000)):
    """Đo thời gian ms và số phép so sánh; tổng số đơn mỗi dòng là n."""
    results = []
    for size in sizes:
        rng = random.Random(18)
        server_a = make_fake_server(rng, size // 2, "A")
        server_b = make_fake_server(rng, size - size // 2, "B")

        time_v1 = timeit.timeit(lambda: merge_v1(server_a, server_b), number=1) * 1000
        time_v2 = timeit.timeit(lambda: merge_v2(server_a, server_b), number=1) * 1000
        count_v1 = merge_v1(server_a, server_b)[1]
        count_v2 = merge_v2(server_a, server_b)[1]
        results.append((size, time_v1, time_v2, count_v1, count_v2))
    return results


def make_fake_server(rng, count, prefix):
    """Có sẵn. Máy chủ giả: count đơn, thời điểm tăng dần (mỗi đơn cách đơn trước 0 đến 2 giây)."""
    second, out = 36000, []
    for k in range(count):
        second += rng.randint(0, 2)
        out.append(("%02d:%02d:%02d" % (second // 3600, second // 60 % 60, second % 60), prefix + "%06d" % k, rng.randint(1, 3)))
    return out
