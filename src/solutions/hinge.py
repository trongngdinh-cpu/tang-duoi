def hinge(y, diem):
    m = [a * s for a, s in zip(y, diem)]
    return sum(max(0, 1 - v) for v in m) / len(m), [-a if v < 1 else 0 for a, v in zip(y, m)]
