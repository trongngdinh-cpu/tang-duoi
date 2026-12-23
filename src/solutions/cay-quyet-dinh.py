import numpy as np

class Cay:
    def __init__(self, sau=3, it_nhat=1):
        self.sau, self.it_nhat = sau, it_nhat

    def fit(self, X, y):
        self.goc = self._dung(X, y, 0)
        return self

    def _cat(self, X, y):  #: Tìm câu hỏi tốt nhất cho nhóm này: thử mọi cột, mọi ngưỡng.
        tot = (np.inf, None, None)
        lan = lambda v: len(v) - (np.bincount(v) ** 2).sum() / len(v)  #: Gini nhân với số mẫu, viết gọn lại. Nhân sẵn để cộng hai bên là so được luôn.
        for j in range(X.shape[1]):
            u = np.unique(X[:, j])
            for t in (u[1:] + u[:-1]) / 2:  #: Chỗ cắt nằm **giữa** hai giá trị kề nhau.
                trai = X[:, j] <= t
                k = trai.sum()
                if min(k, len(y) - k) < self.it_nhat:  #: Không cho phép nhánh quá ít mẫu.
                    continue
                g = lan(y[trai]) + lan(y[~trai])
                if g < tot[0] - 1e-12:  #: Tốt hơn hẳn mới đổi, để kết quả không lật qua lật lại vì sai số làm tròn.
                    tot = (g, j, t)
        return tot

    def _dung(self, X, y, sau):
        la = int(np.bincount(y).argmax())  #: Nếu dừng ở đây thì trả lời bằng lớp đông nhất.
        if sau == self.sau or len(np.unique(y)) == 1:  #: Đủ sâu, hoặc nhóm đã sạch.
            return la
        _, j, t = self._cat(X, y)
        if j is None:  #: Không tìm được chỗ cắt nào hợp lệ.
            return la
        trai = X[:, j] <= t
        return j, t, self._dung(X[trai], y[trai], sau + 1), self._dung(X[~trai], y[~trai], sau + 1)  #: Một nút là tuple (cột, ngưỡng, nhánh trái, nhánh phải). Lá là một con số.

    def predict(self, X):
        ra = []
        for x in X:
            n = self.goc
            while isinstance(n, tuple):  #: Còn là tuple thì còn phải đi xuống.
                n = n[2] if x[n[0]] <= n[1] else n[3]
            ra.append(n)
        return np.array(ra)
