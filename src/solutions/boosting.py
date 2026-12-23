import numpy as np

class Boosting:
    def __init__(self, so_cay=100, lr=0.1):
        self.so_cay, self.lr = so_cay, lr

    def _goc(self, X, r):  #: Tìm cây một câu hỏi khớp phần dư `r` tốt nhất.
        n, tot = len(r), (-np.inf, None)
        k, R = np.arange(1, n), r.sum()
        for j, (tt, v) in enumerate(self._xep):  #: Thứ tự xếp của từng cột đã tính sẵn một lần, dùng lại cho mọi cây.
            c = r[tt].cumsum()[:-1]  #: Tổng phần dư bên trái ở mọi chỗ cắt.
            diem = np.where(v[1:] != v[:-1], c ** 2 / k + (R - c) ** 2 / (n - k), -np.inf)  #: Mức giảm loss ở mỗi chỗ cắt. Hai giá trị bằng nhau thì không được cắt giữa.
            i = int(diem.argmax())
            if diem[i] > tot[0]:
                tot = (diem[i], (j, (v[i] + v[i + 1]) / 2, c[i] / k[i], (R - c[i]) / (n - k[i])))  #: Nhớ cột, ngưỡng, và giá trị trung bình của mỗi bên.
        return tot[1]

    def fit(self, X, y):
        self._xep = [(tt, X[tt, j]) for j, tt in enumerate(np.argsort(X, axis=0, kind="stable").T)]
        self.dau, self.cay = y.mean(), []  #: Dự đoán đầu tiên là trung bình.
        F = np.full(len(y), self.dau)
        self.loss = [float(((y - F) ** 2).mean())]
        for _ in range(self.so_cay):
            g = self._goc(X, y - F)  #: Khớp vào phần **còn sai**, không phải vào `y`.
            if g is None:
                break
            self.cay.append(g)
            F = F + self.lr * np.where(X[:, g[0]] <= g[1], g[2], g[3])  #: Chỉ cộng một phần nhỏ của cây mới.
            self.loss.append(float(((y - F) ** 2).mean()))
        return self

    def predict(self, X):
        return self.dau + self.lr * sum((np.where(X[:, j] <= t, a, b) for j, t, a, b in self.cay), np.zeros(len(X)))  #: Đoán là cộng lại mọi cây, đúng thứ tự đã học.
