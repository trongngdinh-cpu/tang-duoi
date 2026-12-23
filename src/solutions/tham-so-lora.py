def dem(lop, r):
    if any(gan and min(v, ra) < r for v, ra, gan in lop):  #: Hạng lớn hơn cạnh nhỏ nhất thì không tiết kiệm được gì.
        raise ValueError("hạng lớn hơn cỡ ma trận")
    hoc = sum(r * (v + ra) for v, ra, gan in lop if gan)  #: Một ma trận `v × ra` được thay bằng hai ma trận gầy, tổng cộng `r(v + ra)` số.
    return hoc, round(100 * hoc / sum(v * ra for v, ra, _ in lop), 2)
