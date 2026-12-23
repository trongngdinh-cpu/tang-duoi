def dem(lop, r):
    if any(gan and min(v, ra) < r for v, ra, gan in lop):
        raise ValueError("hạng lớn hơn cỡ ma trận")
    hoc = sum(r * (v + ra) for v, ra, gan in lop if gan)
    return hoc, round(100 * hoc / sum(v * ra for v, ra, _ in lop), 2)
