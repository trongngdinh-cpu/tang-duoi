from functools import cache

def xep(buoc):
    ten = sorted(buoc)
    vi, n = {t: i for i, t in enumerate(ten)}, len(ten)
    if any(c not in vi for t in ten for c in buoc[t][2]):
        raise ValueError("cần một bước không có")
    giay, qua = [buoc[t][0] for t in ten], [1 - buoc[t][1] for t in ten]
    can = [sum(1 << vi[c] for c in set(buoc[t][2])) for t in ten]
    het = (1 << n) - 1

    @cache
    def f(m):
        if m == het:
            return 0.0, None
        tot = None
        for i in range(n):
            if not m >> i & 1 and can[i] & m == can[i]:  #: `m` là tập các bước đã chạy, viết thành các bit. Bước nào đủ điều kiện thì mới thử.
                con = f(m | 1 << i)
                if con is None:
                    continue
                v = giay[i] + qua[i] * con[0]  #: Chỉ tốn tiếp phần sau nếu bước này **qua**. Vì vậy bước nhanh mà hay hỏng nên lên đầu.
                if tot is None or v < tot[0] - 1e-9:
                    tot = v, i
        return tot

    if f(0) is None:
        raise ValueError("các bước phụ thuộc vòng tròn")
    m, ra = 0, []
    while m != het:
        i = f(m)[1]
        ra.append(ten[i])
        m |= 1 << i
    return ra, round(f(0)[0], 3)
