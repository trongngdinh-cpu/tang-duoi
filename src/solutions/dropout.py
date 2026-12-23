import numpy as np

class Dropout:
    def __init__(self, p, hat=0):
        if not 0 <= p < 1:  #: Tắt 100% thì chia cho 0, nên không cho phép.
            raise ValueError("p phải trong [0, 1)")
        self.p, self.r, self.m = p, np.random.default_rng(hat), 1.0  #: Nhớ mặt nạ `m`, vì lượt ngược phải dùng đúng cái đã dùng lúc xuôi.

    def xuoi(self, x, train):
        self.m = (self.r.random(x.shape) >= self.p) / (1 - self.p) if train and self.p else 1.0  #: Tung đồng xu cho từng ô rồi bù luôn. Không train thì mặt nạ là 1.
        return x * self.m

    def nguoc(self, G):
        return G * self.m  #: Neuron nào đã bị tắt thì gradient của nó cũng bằng 0.
