import numpy as np

class GaussNB:
    def fit(self, X, y):
        self.lop, them = np.unique(y), 1e-9 * X.var(axis=0).max()  #: Cộng một chút vào phương sai, để cột không đổi không gây chia cho 0.
        self.log_prior = np.log([(y == c).mean() for c in self.lop])
        self.m = np.array([X[y == c].mean(axis=0) for c in self.lop])  #: Mỗi lớp, mỗi cột có riêng một hình chuông.
        self.v = np.array([X[y == c].var(axis=0) for c in self.lop]) + them
        return self

    def predict(self, X):
        d = -0.5 * (np.log(2 * np.pi * self.v) + (X[:, None, :] - self.m) ** 2 / self.v).sum(axis=-1)  #: Cộng log của từng cột, vì giả định các cột độc lập với nhau. Đó là chữ "naive".
        return self.lop[(d + self.log_prior).argmax(axis=1)]
