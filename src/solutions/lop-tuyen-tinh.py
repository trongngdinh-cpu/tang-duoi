import numpy as np

class Linear:
    def __init__(self, vao, ra, hat=0):
        self.W = np.random.default_rng(hat).normal(0, (2 / vao) ** 0.5, (vao, ra))
        self.b = np.zeros(ra)

    def xuoi(self, x):
        self.x = x  #: Nhớ lại đầu vào, vì lượt ngược sẽ cần.
        return x @ self.W + self.b

    def nguoc(self, G):
        x, g = self.x.reshape(-1, self.W.shape[0]), G.reshape(-1, self.W.shape[1])
        self.dW, self.db = x.T @ g, g.sum(axis=0)  #: Gradient của trọng số là đầu vào nhân với gradient từ trên xuống.
        return G @ self.W.T  #: Trả gradient cho lớp phía dưới. Mỗi lớp chỉ cần biết việc của mình.
