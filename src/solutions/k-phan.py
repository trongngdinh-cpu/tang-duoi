import numpy as np

def cv(tao, X, y, thuoc, k=5, hat=0):
    n = len(y)
    if not 2 <= k <= n:
        raise ValueError(f"k phải từ 2 tới {n}")
    phan, diem = np.array_split(np.random.default_rng(hat).permutation(n), k), []
    for i, val in enumerate(phan):
        train = np.concatenate(phan[:i] + phan[i + 1:])
        diem.append(float(thuoc(y[val], tao().fit(X[train], y[train]).predict(X[val]))))
    return float(np.mean(diem)), float(np.std(diem)), diem
