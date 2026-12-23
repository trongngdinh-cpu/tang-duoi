def tim_lac(n, chay_tu, lan=20, nguong=0.3):
    nho = {}

    def p(k):
        if k not in nho:
            nho[k] = sum(bool(chay_tu(k, h)) for h in range(lan)) / lan
        return nho[k]

    if p(0) == 0:
        return {"buoc": None, "truoc": 0.0, "sau": 0.0, "so_chay": lan}
    lo, hi = 0, n
    while hi - lo > 1:
        g = (lo + hi) // 2
        if p(g) < p(0) * nguong:
            hi = g
        else:
            lo = g
    truoc, sau = p(lo), p(hi)
    return {"buoc": hi, "truoc": round(truoc, 3), "sau": round(sau, 3), "so_chay": len(nho) * lan}
