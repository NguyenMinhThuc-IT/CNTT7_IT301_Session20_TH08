"""Tốc độ bốc dỡ nhỏ nhất ở cảng Gemadept: hai giải pháp cùng kết quả (thử lần lượt, tìm nhị phân trên đáp án), đo so sánh."""
import random
import timeit


def make_ships():
    """Có sẵn. Dữ liệu mẫu: các tàu chờ cập bến theo thứ tự, mỗi tàu là (mã tàu, số container)."""
    return [("GMD01", 340), ("GMD02", 125), ("GMD03", 610), ("GMD04", 90), ("GMD05", 455)]


def hours_needed(ships, speed):
    """Có sẵn. Tổng số giờ khi bốc dỡ speed container mỗi giờ: mỗi tàu cần ceil(container / speed) giờ, các tàu làm lần lượt."""
    return sum((count + speed - 1) // speed for _, count in ships)


def check_hours(text):
    """Có sẵn. Số giờ là số nguyên từ 1 đến 10000; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= 10000:
        raise ValueError("Số giờ phải là số nguyên từ 1 đến 10000")
    return int(t)


def check_feasible(ships, hours):
    """Báo lỗi khi không có tàu, hoặc khi số giờ ít hơn số tàu (mỗi tàu cần ít nhất 1 giờ)."""
    if not ships:
        raise ValueError("Chưa có tàu nào")
    if hours < len(ships):
        raise ValueError(f"Không thể xong {len(ships)} tàu trong {hours} giờ")


def min_speed_v1(ships, hours):
    """Giải pháp 1: thử speed = 1, 2, 3, ... đến khi kịp; trả (speed nhỏ nhất, số lần gọi hours_needed)."""
    check_feasible(ships, hours)
    speed = 1
    checks = 0
    while True:
        checks += 1
        if hours_needed(ships, speed) <= hours:
            return speed, checks
        speed += 1


def min_speed_v2(ships, hours):
    """Giải pháp 2: cùng kết quả; tìm nhị phân trên đoạn tốc độ [1, số container lớn nhất của một tàu].

    Tốc độ càng lớn thì số giờ càng ít (đơn điệu), nên tìm vị trí đầu tiên "kịp". Trả (speed, số lần gọi hours_needed).
    """
    check_feasible(ships, hours)
    lo = 1
    hi = max(count for _, count in ships)
    checks = 0
    # Tìm kiếm nhị phân đoạn [lo, hi] với bất biến: đáp án nhỏ nhất luôn nằm trong [lo, hi]
    while lo < hi:
        mid = (lo + hi) // 2
        checks += 1
        if hours_needed(ships, mid) <= hours:
            hi = mid  # mid kịp -> thử tốc độ nhỏ hơn ở nửa trái [lo, mid]
        else:
            lo = mid + 1  # mid không kịp -> bỏ nửa trái, tìm trong [mid + 1, hi]
    return lo, checks


def choose(which):
    """Trả hàm của giải pháp which ("1" hoặc "2")."""
    choice = str(which).strip()
    if choice == "1":
        return min_speed_v1
    if choice == "2":
        return min_speed_v2
    raise ValueError("Giải pháp phải là 1 hoặc 2")


def add_ship(ships, code, count_text):
    """Thêm tàu vào cuối hàng chờ: mã GMD + 2 chữ số không trùng, số container nguyên 1 đến 5000; trả mã."""
    clean_code = code.strip().upper()
    if len(clean_code) != 5 or not clean_code.startswith("GMD") or not clean_code[3:].isdigit():
        raise ValueError("Mã tàu phải có dạng GMD và 2 chữ số")
    if any(existing == clean_code for existing, _ in ships):
        raise ValueError(f"Mã tàu đã có: {clean_code}")

    raw_count = str(count_text).strip()
    if not raw_count.isdigit() or not (1 <= int(raw_count) <= 5000):
        raise ValueError("Số container phải là số nguyên từ 1 đến 5000")

    ships.append((clean_code, int(raw_count)))
    return clean_code


def fake_ships(rng, count):
    """Có sẵn. count tàu giả, mỗi tàu 1 đến 5000 container."""
    return [("T%05d" % k, rng.randint(1, 5000)) for k in range(count)]


def benchmark(sizes=(100, 200, 400)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2, lần kiểm tra 1, lần kiểm tra 2); số giờ = 3n; hạt giống 20."""
    results = []
    for n in sizes:
        rng = random.Random(20)
        ships = fake_ships(rng, n)
        hours = 3 * n

        _, c1 = min_speed_v1(ships, hours)
        _, c2 = min_speed_v2(ships, hours)

        t1 = timeit.timeit(lambda: min_speed_v1(ships, hours), number=1) * 1000
        t2 = timeit.timeit(lambda: min_speed_v2(ships, hours), number=1) * 1000
        results.append((n, round(t1, 1), round(t2, 1), c1, c2))
    return results