import numpy as np

class SVM:
    def __init__(self, lam=0.01, buoc=3000):
        self.lam, self.buoc = lam, buoc

    def fit(self, X, y):
        n, w, b = len(X), np.zeros(X.shape[1]), 0.0
        tw, tb, dem, t0 = np.zeros_like(w), 0.0, 0, 1 / self.lam  #: Để lấy trung bình các bước ở nửa sau, và làm dịu bước đi lúc đầu.
        for t in range(self.buoc):
            lr = 1 / (self.lam * (t + t0))  #: Bước đi nhỏ dần theo thời gian.
            v = y * (X @ w + b) < 1  #: Những điểm phạm lề. Chỉ chúng mới có gradient.
            w = w - lr * (self.lam * w - (y[v, None] * X[v]).sum(axis=0) / n)  #: Phần đầu kéo `w` nhỏ lại để lề rộng ra. Phần sau đẩy ranh giới ra xa các điểm phạm lề.
            b = b + lr * y[v].sum() / n
            if t >= self.buoc // 2:  #: Hinge loss có góc nhọn nên các bước cuối vẫn dao động. Lấy trung bình cho êm.
                tw, tb, dem = tw + w, tb + b, dem + 1
        self.w, self.b = tw / dem, tb / dem
        return self

    def diem(self, X):
        return X @ self.w + self.b

    def predict(self, X):
        return np.where(self.diem(X) >= 0, 1, -1)  #: Nhãn là +1 hoặc −1, theo dấu của điểm số.
