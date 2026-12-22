def can(n):
    lo, hi = 0, n
    while lo < hi:
        giua = (lo + hi + 1) // 2
        if giua * giua <= n:
            lo = giua
        else:
            hi = giua - 1
    return lo
