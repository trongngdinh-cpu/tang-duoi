def gop(cac_may):
    n = sum(m[0] for m in cac_may)
    if n == 0:
        return 0, 0.0, 0.0
    tb = sum(k * m for k, m, _ in cac_may) / n
    return n, tb, sum(k * (v + (m - tb) ** 2) for k, m, v in cac_may) / n
