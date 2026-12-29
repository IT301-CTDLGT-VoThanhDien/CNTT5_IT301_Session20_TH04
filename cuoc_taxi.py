"""Tính cước taxi Vinasun theo bậc quãng đường: tra bậc bằng bisect, cước lũy tiến theo từng bậc."""
from bisect import bisect_left
import re

LIMITS = [10, 100, 300]  # ngưỡng bậc theo đơn vị 0,1 km: đến 1 km, đến 10 km, đến 30 km, trên 30 km
RATES = {"4": [12000, 15800, 13600, 11000], "7": [13000, 17600, 15000, 12400]}  # đồng/km mỗi bậc
NAMES = {"4": "xe 4 chỗ", "7": "xe 7 chỗ"}
DISTANCE_ERROR = "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"
DISTANCE_PATTERN = re.compile(r"0*([0-9]{1,3})(?:\.([0-9]))?")


def money(value):
    """Có sẵn. 188200 -> "188.200đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def show_km(tenths):
    """Có sẵn. 125 -> "12.5 km"."""
    return "%d.%d km" % (tenths // 10, tenths % 10)


def check_car(text):
    """Loại xe "4" hoặc "7"; trả chuỗi đã bỏ khoảng trắng."""
    car = text.strip()
    if car not in RATES:
        raise ValueError("Loại xe phải là 4 hoặc 7")
    return car


def parse_km(text):
    """Đọc quãng đường "12.5" (tối đa một chữ số thập phân, 0.1 đến 999.9); trả số nguyên theo đơn vị 0,1 km."""
    match = DISTANCE_PATTERN.fullmatch(text.strip())
    if match is None:
        raise ValueError(DISTANCE_ERROR)
    whole, fraction = match.groups()
    tenths = int(whole) * 10 + int(fraction or "0")
    if tenths == 0:
        raise ValueError(DISTANCE_ERROR)
    return tenths


def tier_of(tenths):
    """Bậc (0 đến 3) của quãng đường; ngưỡng thuộc bậc dưới ("đến 10 km" gồm 10 km). Dùng bisect, không if."""
    return bisect_left(LIMITS, tenths)


def fare(car, tenths):
    """Cước lũy tiến (đồng): mỗi bậc tính phần quãng đường nằm trong bậc đó nhân đơn giá của bậc."""
    rates = RATES[car]
    low = 0
    total = 0
    # Chỉ tính phần quãng đường nằm giữa hai ngưỡng của mỗi bậc.
    for index, high in enumerate(LIMITS):
        if tenths <= high:
            return total + (tenths - low) * rates[index] // 10
        total += (high - low) * rates[index] // 10
        low = high
    return total + (tenths - low) * rates[-1] // 10


def many_trips(car, text):
    """Đọc "12.5; 0.8; 31" (bỏ phần rỗng); trả list (quãng đường, bậc, cước). Sai một chuyến thì báo "Chuyến thứ <k>: <lỗi>"."""
    rows = []
    for part in text.split(";"):
        if not part.strip():
            continue
        try:
            tenths = parse_km(part)
        except ValueError as error:
            raise ValueError(f"Chuyến thứ {len(rows) + 1}: {error}") from error
        rows.append((tenths, tier_of(tenths), fare(car, tenths)))
    if not rows:
        raise ValueError("Chưa nhập chuyến nào")
    return rows
