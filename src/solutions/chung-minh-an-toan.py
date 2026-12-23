import math

def can_tren(lot, thu, tin=0.95):
    if lot >= thu:
        return 1.0
    lg = math.lgamma

    def duoi(p):
        return sum(math.exp(lg(thu + 1) - lg(k + 1) - lg(thu - k + 1) + k * math.log(p) + (thu - k) * math.log1p(-p)) for k in range(lot + 1))  #: Nếu tỉ lệ thật là p thì xác suất chỉ thấy từng này lần lọt là bao nhiêu.

    a, b = 0.0, 1.0
    for _ in range(60):
        m = (a + b) / 2
        if m < 1 and duoi(m) > 1 - tin:  #: Tìm p lớn nhất mà kết quả vừa thấy vẫn còn hợp lý. Thử 100 lần không lọt chỉ cho phép nói "dưới khoảng 3%".
            a = m
        else:
            b = m
    return round(a, 5)


def can_thu(p, tin=0.95):
    return math.ceil(math.log(1 - tin) / math.log(1 - p) - 1e-9)


def it_nhat_mot(p, n):
    return round(1 - (1 - p) ** n, 4)  #: Tỉ lệ nhỏ mà thử nhiều lần thì gần như chắc chắn có một lần lọt.
