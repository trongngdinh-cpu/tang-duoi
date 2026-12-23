import numpy as np

class Logistic:
    def __init__(self, lr=0.5, buoc=3000, lam=0.0):
        self.lr, self.buoc, self.lam = lr, buoc, lam

    def fit(self, X, y):
        n = len(X)
        self.w, self.b, self.loss = np.zeros(X.shape[1]), 0.0, []  #: Bắt đầu từ 0, và một list để ghi lại loss.
        for k in range(self.buoc):
            p = self.xac_suat(X)  #: Lượt xuôi.
            if k % 100 == 0:
                q = np.clip(p, 1e-12, 1 - 1e-12)  #: Kẹp lại để không lấy log của 0. Chỉ dùng cho việc in loss, không ảnh hưởng tới gradient.
                self.loss.append(float(-(y * np.log(q) + (1 - y) * np.log(1 - q)).mean() + self.lam / 2 * (self.w ** 2).sum()))  #: Cross-entropy, cộng phần phạt trọng số lớn.
            e = p - y  #: Sai bao nhiêu: đây là toàn bộ gradient theo điểm số.
            self.w = self.w - self.lr * (X.T @ e / n + self.lam * self.w)  #: Phần `lam * w` kéo trọng số về gần 0. Không phạt `b`, vì độ lệch không làm model phức tạp thêm.
            self.b -= self.lr * e.mean()
        return self

    def xac_suat(self, X):
        return 1 / (1 + np.exp(-np.clip(X @ self.w + self.b, -500, 500)))  #: Kẹp điểm số trong ±500 để `exp` không tràn.

    def predict(self, X, nguong=0.5):  #: Ngưỡng để mở cho người dùng chỉnh, không đóng cứng 0.5.
        return (self.xac_suat(X) >= nguong).astype(int)
