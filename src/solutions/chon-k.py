import numpy as np

def chon_k(X, y, cac_k):
    D = ((X[:, None] - X[None]) ** 2).sum(axis=-1)
    np.fill_diagonal(D, np.inf)  #: Không cho một điểm tự làm hàng xóm của mình, nếu không k = 1 luôn đúng 100%.
    tt, tot = np.argsort(D, axis=1, kind="stable")[:, :-1], (None, -1.0)  #: Xếp hàng xóm một lần, dùng chung cho mọi k.
    for k in sorted(cac_k):
        d = float(np.mean([np.bincount(y[h[:k]]).argmax() == t for h, t in zip(tt, y)]))
        if d >= tot[1]:  #: Bằng điểm thì lấy k lớn hơn, vì nó ít bị một điểm nhiễu kéo đi.
            tot = (k, d)
    return tot
