import math

def nen_mua(n, train, val, muc_tieu):
    u = [1 / math.sqrt(k) for k in n]
    mu, mv = sum(u) / len(u), sum(val) / len(val)
    b = sum((x - mu) * (y - mv) for x, y in zip(u, val)) / sum((x - mu) ** 2 for x in u)
    a = mv - b * mu
    if a >= muc_tieu or b <= 1e-12:
        return a, None
    return a, math.ceil((b / (muc_tieu - a)) ** 2 - 1e-6)
