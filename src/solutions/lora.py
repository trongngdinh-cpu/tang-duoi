import numpy as np

class LoRA:
    def __init__(self, W, r, alpha, hat=0):
        vao, ra = W.shape
        self.W, self.s = W, alpha / r
        self.A, self.B = np.random.default_rng(hat).normal(0, 1 / r, (r, vao)), np.zeros((ra, r))

    def xuoi(self, x):
        self.x = x
        self.h = x @ self.A.T
        return x @ self.W + self.s * self.h @ self.B.T

    def nguoc(self, G):
        gh = self.s * G @ self.B
        self.dB, self.dA = self.s * G.T @ self.h, gh.T @ self.x
        return G @ self.W.T + gh @ self.A

    def gop(self):
        return self.W + self.s * (self.B @ self.A).T
