import numpy as np

class LoRA:
    def __init__(self, W, r, alpha, hat=0):
        vao, ra = W.shape
        self.W, self.s = W, alpha / r  #: Trọng số gốc, đóng băng. `s` là hệ số $\alpha / r$.
        self.A, self.B = np.random.default_rng(hat).normal(0, 1 / r, (r, vao)), np.zeros((ra, r))  #: A ngẫu nhiên, B toàn 0, nên lúc đầu phần sửa đúng bằng 0.

    def xuoi(self, x):
        self.x = x
        self.h = x @ self.A.T  #: Đi qua chỗ hẹp: chỉ còn `r` số. Giữ lại cho lượt ngược.
        return x @ self.W + self.s * self.h @ self.B.T  #: Gốc cộng phần sửa.

    def nguoc(self, G):
        gh = self.s * G @ self.B  #: Gradient tại chỗ hẹp.
        self.dB, self.dA = self.s * G.T @ self.h, gh.T @ self.x  #: Chỉ tính gradient cho A và B. Không tính cho W, đó là chỗ tiết kiệm.
        return G @ self.W.T + gh @ self.A  #: Vẫn phải gửi gradient về lớp trước, qua cả hai đường.

    def gop(self):  #: Gộp phần sửa vào trọng số gốc, lúc chạy thật không tốn thêm gì.
        return self.W + self.s * (self.B @ self.A).T
