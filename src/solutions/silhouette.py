import numpy as np

def silhouette(X, nhan):
    cum = np.unique(nhan)
    if len(cum) < 2:
        raise ValueError("cần ít nhất hai cụm")
    D = np.sqrt(((X[:, None] - X[None]) ** 2).sum(-1))
    tong = np.stack([D[:, nhan == c].sum(axis=1) for c in cum], axis=1)
    co = np.array([(nhan == c).sum() for c in cum])  #: Số điểm của mỗi cụm.
    cua = np.searchsorted(cum, nhan)
    hang, so = np.arange(len(X)), co[cua]
    a = tong[hang, cua] / np.maximum(so - 1, 1)  #: `a`: khoảng cách trung bình tới các bạn cùng cụm. Trừ 1 vì không tính chính mình.
    khac = tong / co
    khac[hang, cua] = np.inf
    b = khac.min(axis=1)  #: `b`: khoảng cách trung bình tới cụm **khác** gần nhất.
    return np.where(so == 1, 0, (b - a) / np.maximum(np.maximum(a, b), 1e-300))  #: Gần 1 là nằm đúng chỗ, gần 0 là ở ranh giới, âm là có lẽ vào nhầm cụm.
