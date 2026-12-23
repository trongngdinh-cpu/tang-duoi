import numpy as np

def sig(z):
    return 1 / (1 + np.exp(-np.clip(z, -500, 500)))

def goc(X, r):
    n, R, tot = len(r), r.sum(), (-np.inf, None, None)
    k = np.arange(1, n)
    for j in range(X.shape[1]):
        tt = np.argsort(X[:, j], kind="stable")
        v, c = X[tt, j], r[tt].cumsum()[:-1]
        d = np.where(v[1:] != v[:-1], c ** 2 / k + (R - c) ** 2 / (n - k), -np.inf)
        i = int(d.argmax())
        if d[i] > tot[0]:
            tot = (d[i], j, (v[i] + v[i + 1]) / 2)
    return tot[1:]

def log_odds(X, y, so_cay=100, lr=0.3):
    p = y.mean()
    dau, cay = np.log(p / (1 - p)), []  #: Bắt đầu từ log-odds chung của cả tập.
    F = np.full(len(y), dau)
    la = lambda r, h: float(np.clip(r.sum() / (h.sum() + 1e-9), -4, 4))  #: Giá trị của lá là tổng phần dư chia tổng độ cong. Chặn lại để lá toàn một lớp không nhảy quá xa.
    for _ in range(so_cay):
        q = sig(F)
        r, h = y - q, q * (1 - q)  #: Phần dư là nhãn trừ xác suất. Mẫu nào đoán chắc rồi thì `h` gần 0.
        j, t = goc(X, r)
        if j is None:
            break
        L = X[:, j] <= t
        a, b = la(r[L], h[L]), la(r[~L], h[~L])
        cay.append((j, t, a, b))
        F = F + lr * np.where(L, a, b)  #: Mỗi cây chỉ được sửa một phần nhỏ, để nhiều cây cùng góp.

    def du_doan(Z):
        return sig(dau + lr * sum((np.where(Z[:, j] <= t, a, b) for j, t, a, b in cay), np.zeros(len(Z))))
    return du_doan
