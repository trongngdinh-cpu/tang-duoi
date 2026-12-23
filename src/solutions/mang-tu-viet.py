import numpy as np

class Mang:
    def __init__(self, vao, an, ra, hat=0):
        self.r = np.random.default_rng(hat)  #: Trọng số khởi tạo kiểu He cho lớp giữa có ReLU.
        self.p = {"W1": self.r.normal(0, (2 / vao) ** 0.5, (vao, an)), "b1": np.zeros(an),  #: Mọi tham số để trong một dict, nhờ vậy vòng cập nhật chỉ cần một dòng.
                  "W2": self.r.normal(0, (2 / an) ** 0.5, (an, ra)), "b2": np.zeros(ra)}

    def _xuoi(self, X):
        p = self.p
        z = X @ p["W1"] + p["b1"]
        h = np.maximum(z, 0)
        s = h @ p["W2"] + p["b2"]
        s = s - s.max(axis=1, keepdims=True)  #: Trừ số lớn nhất ở mỗi hàng để `exp` không tràn.
        return z, h, s - np.log(np.exp(s).sum(axis=1, keepdims=True))  #: Trả về **log** của xác suất. An toàn hơn là tính xác suất rồi mới lấy log.

    def loss_grad(self, X, y):
        z, h, logp = self._xuoi(X)
        n, hang = len(X), np.arange(len(X))
        d2 = np.exp(logp)  #: δ của lớp cuối: xác suất trừ đáp án, chia số mẫu.
        d2[hang, y] -= 1
        d2 /= n
        d1 = (d2 @ self.p["W2"].T) * (z > 0)  #: δ của lớp giữa.
        return float(-logp[hang, y].mean()), {"W1": X.T @ d1, "b1": d1.sum(axis=0), "W2": h.T @ d2, "b2": d2.sum(axis=0)}  #: Loss, và gradient cùng tên cùng shape với tham số.

    def du_doan(self, X):
        return self._xuoi(X)[2].argmax(axis=1)

    def fit(self, X, y, lr, epoch, batch=32):
        ra = []
        for _ in range(epoch):
            tt, loss = self.r.permutation(len(X)), []  #: Xáo lại mỗi epoch.
            for k in range(0, len(X), batch):
                i = tt[k:k + batch]
                L, g = self.loss_grad(X[i], y[i])
                loss.append(L)
                for t in self.p:
                    self.p[t] -= lr * g[t]  #: Bước học, cho cả bốn tham số.
            ra.append(float(np.mean(loss)))
        return ra
