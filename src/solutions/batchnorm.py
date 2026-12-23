import numpy as np

class BatchNorm:
    def __init__(self, d, da=0.1, eps=1e-5):
        self.gamma, self.beta = np.ones(d), np.zeros(d)  #: Hai tham số học được. Lúc đầu nhân 1 cộng 0, tức là chưa đổi gì.
        self.tb, self.ps = np.zeros(d), np.ones(d)  #: Trung bình và phương sai tích lũy, dành cho lúc chạy thật.
        self.da, self.eps = da, eps

    def xuoi(self, x, train):
        tb, ps = self.tb, self.ps  #: Mặc định dùng số tích lũy.
        if train:
            tb, ps = x.mean(axis=0), x.var(axis=0)  #: Lúc train thì dùng số của chính batch này, tính theo **cột**.
            self.tb = (1 - self.da) * self.tb + self.da * tb  #: Cập nhật từ từ: giữ 90% số cũ, thêm 10% số mới.
            self.ps = (1 - self.da) * self.ps + self.da * x.var(axis=0, ddof=1)  #: PyTorch dùng công thức chia $n - 1$ cho số tích lũy, nên ở đây cũng vậy để ra cùng kết quả.
        return self.gamma * (x - tb) / np.sqrt(ps + self.eps) + self.beta  #: Chuẩn hóa rồi mới nhân và cộng. `eps` để không chia cho 0.
