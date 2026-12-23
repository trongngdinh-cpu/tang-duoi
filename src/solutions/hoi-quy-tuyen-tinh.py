import numpy as np

class HoiQuy:
    def __init__(self, cach="cong_thuc", lr=0.1, buoc=5000):
        self.cach, self.lr, self.buoc = cach, lr, buoc

    def fit(self, X, y):
        A = np.c_[X, np.ones(len(X))]  #: Thêm cột toàn số 1, để độ lệch `b` thành một trọng số bình thường.
        if self.cach == "cong_thuc":
            t = np.linalg.lstsq(A, y, rcond=None)[0]  #: Giải bình phương nhỏ nhất. Không tự nghịch đảo ma trận, vì cách đó hỏng khi có cột thừa.
        else:
            t = np.zeros(A.shape[1])
            for _ in range(self.buoc):
                t -= self.lr * 2 / len(A) * A.T @ (A @ t - y)  #: Hoặc đi từng bước ngược gradient.
        self.w, self.b = t[:-1], t[-1]  #: Tách phần tử cuối ra làm độ lệch.
        return self

    def predict(self, X):
        return X @ self.w + self.b  #: Đoán chỉ là một phép nhân ma trận.
