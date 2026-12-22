import numpy as np

class BatchNorm:
    def __init__(self, d, da=0.1, eps=1e-5):
        self.gamma, self.beta = np.ones(d), np.zeros(d)
        self.tb, self.ps = np.zeros(d), np.ones(d)
        self.da, self.eps = da, eps

    def xuoi(self, x, train):
        tb, ps = self.tb, self.ps
        if train:
            tb, ps = x.mean(axis=0), x.var(axis=0)
            self.tb = (1 - self.da) * self.tb + self.da * tb
            self.ps = (1 - self.da) * self.ps + self.da * x.var(axis=0, ddof=1)
        return self.gamma * (x - tb) / np.sqrt(ps + self.eps) + self.beta
