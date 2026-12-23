import numpy as np

def gom(X, k, lan=10, hat=0):
    r, n, tot = np.random.default_rng(hat), len(X), (None, None, np.inf)
    for _ in range(lan):  #: Chạy nhiều lần, giữ lần có J nhỏ nhất.
        tam = [X[r.integers(n)]]  #: k-means++: tâm đầu tiên chọn bừa.
        while len(tam) < k:
            d2 = ((X[:, None] - np.array(tam)) ** 2).sum(-1).min(axis=1)  #: Với mỗi điểm: bình phương khoảng cách tới tâm **gần nhất** đã có.
            tam.append(X[r.choice(n, p=d2 / d2.sum()) if d2.sum() > 0 else r.integers(n)])  #: Điểm càng xa các tâm đang có càng dễ được chọn làm tâm mới.
        tam, nhan = np.array(tam, dtype=float), None
        while True:
            D = ((X[:, None] - tam) ** 2).sum(-1)  #: Bảng khoảng cách từ mọi điểm tới mọi tâm, nhờ thêm một chiều bằng `None`.
            moi = D.argmin(axis=1)
            if nhan is not None and np.array_equal(moi, nhan):  #: Không ai đổi cụm nữa: dừng.
                break
            nhan, gan = moi, D.min(axis=1)
            for c in range(k):
                if (nhan == c).any():
                    tam[c] = X[nhan == c].mean(axis=0)  #: Dời tâm về giữa cụm.
                else:
                    tam[c] = X[gan.argmax()]  #: Cụm bị rỗng thì đặt tâm vào điểm đang ở xa tâm của nó nhất.
        J = float(((X - tam[nhan]) ** 2).sum())
        if J < tot[2]:
            tot = (nhan, tam, J)
    return tot
