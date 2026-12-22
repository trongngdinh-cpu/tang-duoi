def suc_cho(hang, ngay):
    def so_ngay(suc):
        dem, dang = 1, 0
        for x in hang:
            if dang + x > suc:
                dem, dang = dem + 1, 0
            dang += x
        return dem

    lo, hi = max(hang), sum(hang)
    while lo < hi:
        giua = (lo + hi) // 2
        if so_ngay(giua) <= ngay:
            hi = giua
        else:
            lo = giua + 1
    return lo
