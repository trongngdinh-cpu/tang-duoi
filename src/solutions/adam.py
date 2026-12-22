import numpy as np

class Adam:
    def __init__(self, lr=1e-3, b1=0.9, b2=0.999, eps=1e-8, decay=0.0):
        self.lr, self.b1, self.b2, self.eps, self.decay = lr, b1, b2, eps, decay
        self.m = self.v = 0.0
        self.t = 0

    def buoc(self, w, g):
        self.t += 1
        self.m = self.b1 * self.m + (1 - self.b1) * g
        self.v = self.b2 * self.v + (1 - self.b2) * g * g
        m = self.m / (1 - self.b1 ** self.t)
        v = self.v / (1 - self.b2 ** self.t)
        return w - self.lr * m / (np.sqrt(v) + self.eps) - self.lr * self.decay * w
