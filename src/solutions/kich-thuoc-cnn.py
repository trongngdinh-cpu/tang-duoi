from math import prod

def xem(co, lop):
    ra, n = [], 0
    for ten, *d in lop:
        if ten == "conv":
            C, k, s, p = d
            n += k * k * co[0] * C + C  #: Một kernel `k × k` cho mỗi cặp kênh vào và ra. Không phụ thuộc ảnh to hay nhỏ.
            co = (C, *((c + 2 * p - k) // s + 1 for c in co[1:]))  #: Ảnh cộng viền, trừ kernel, rồi đếm số bước nhảy.
        elif ten == "pool":
            co = (co[0], co[1] // d[0], co[2] // d[0])
        elif ten == "phang":
            co = (prod(co),)
        else:
            n += co[0] * d[0] + d[0]  #: Lớp nối đầy đủ thường chiếm phần lớn tham số của cả mạng.
            co = (d[0],)
        ra.append(co)
    return ra, n
