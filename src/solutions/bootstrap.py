import numpy as np

def khoang(ds, thuoc, lan=2000, muc=0.95, hat=0):
    ds, r = np.asarray(ds), np.random.default_rng(hat)  #: Đổi sang mảng để lấy phần tử theo một loạt vị trí cùng lúc.
    n = len(ds)
    kq = [thuoc(ds[r.integers(0, n, n)]) for _ in range(lan)]  #: `r.integers(0, n, n)` là n vị trí ngẫu nhiên, cho phép trùng, tức là bốc có thả lại. Tính thước đo trên mỗi bộ.
    duoi, tren = np.percentile(kq, [(1 - muc) / 2 * 100, (1 + muc) / 2 * 100])  #: Mức 95% thì bỏ 2,5% mỗi đầu.
    return float(duoi), float(tren)
