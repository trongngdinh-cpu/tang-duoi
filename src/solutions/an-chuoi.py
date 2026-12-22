def toc_do(nai, gio):
    lo, hi = 1, max(nai)
    while lo < hi:
        v = (lo + hi) // 2
        if sum((x + v - 1) // v for x in nai) <= gio:
            hi = v
        else:
            lo = v + 1
    return lo
