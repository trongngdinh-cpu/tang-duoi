import numpy as np

def khoang(ds, thuoc, lan=2000, muc=0.95, hat=0):
    ds, r = np.asarray(ds), np.random.default_rng(hat)
    n = len(ds)
    kq = [thuoc(ds[r.integers(0, n, n)]) for _ in range(lan)]
    duoi, tren = np.percentile(kq, [(1 - muc) / 2 * 100, (1 + muc) / 2 * 100])
    return float(duoi), float(tren)
