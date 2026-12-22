def chia_deu(viec, k):
    def so_gpu(t):
        dem, dang = 1, 0
        for x in viec:
            if dang + x > t:
                dem, dang = dem + 1, 0
            dang += x
        return dem

    lo, hi = max(viec), sum(viec)
    while lo < hi:
        giua = (lo + hi) // 2
        if so_gpu(giua) <= k:
            hi = giua
        else:
            lo = giua + 1
    return lo
