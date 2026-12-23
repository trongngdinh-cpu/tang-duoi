import numpy as np

class KNN:
    def __init__(self, k=3):
        self.k = k

    def fit(self, X, y):
        self.X, self.y = np.asarray(X, dtype=float), list(y)  #: "Train" chỉ là cất dữ liệu đi.
        return self

    def _mot(self, q):
        d = np.linalg.norm(self.X - q, axis=1)  #: Khoảng cách từ `q` tới mọi điểm, tính một lần nhờ broadcasting.
        phieu = {}
        for i in np.argsort(d, kind="stable")[:self.k]:  #: `kind="stable"` để hai điểm bằng khoảng cách luôn ra cùng một thứ tự.
            so, tong = phieu.get(self.y[i], (0, 0.0))
            phieu[self.y[i]] = (so - 1, tong + d[i])  #: Ghi (âm số phiếu, tổng khoảng cách). Để số phiếu âm thì `min` sẽ chọn lớp nhiều phiếu nhất.
        return min(phieu, key=phieu.get)  #: Hòa phiếu thì tuple so tiếp tới tổng khoảng cách, bên gần hơn thắng.

    def predict(self, Q):
        return [self._mot(q) for q in np.asarray(Q, dtype=float)]
