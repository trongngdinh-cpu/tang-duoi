import numpy as np

class Dropout:
    def __init__(self, p, hat=0):
        if not 0 <= p < 1:
            raise ValueError("p phải trong [0, 1)")
        self.p, self.r, self.m = p, np.random.default_rng(hat), 1.0

    def xuoi(self, x, train):
        self.m = (self.r.random(x.shape) >= self.p) / (1 - self.p) if train and self.p else 1.0
        return x * self.m

    def nguoc(self, G):
        return G * self.m
