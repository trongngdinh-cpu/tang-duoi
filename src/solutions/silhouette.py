import numpy as np

def silhouette(X, nhan):
    cum = np.unique(nhan)
    if len(cum) < 2:
        raise ValueError("cần ít nhất hai cụm")
    D = np.sqrt(((X[:, None] - X[None]) ** 2).sum(-1))
    tong = np.stack([D[:, nhan == c].sum(axis=1) for c in cum], axis=1)
    co = np.array([(nhan == c).sum() for c in cum])
    cua = np.searchsorted(cum, nhan)
    hang, so = np.arange(len(X)), co[cua]
    a = tong[hang, cua] / np.maximum(so - 1, 1)
    khac = tong / co
    khac[hang, cua] = np.inf
    b = khac.min(axis=1)
    return np.where(so == 1, 0, (b - a) / np.maximum(np.maximum(a, b), 1e-300))
