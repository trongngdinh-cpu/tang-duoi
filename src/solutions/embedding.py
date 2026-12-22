import numpy as np

class Embedding:
    def __init__(self, V, d, dem=None, hat=0):
        self.E, self.dem = np.random.default_rng(hat).normal(0, 1, (V, d)), dem
        if dem is not None:
            self.E[dem] = 0

    def xuoi(self, ids):
        for x in (ids.min(), ids.max()):
            if not 0 <= x < len(self.E):
                raise IndexError(f"token {x} nằm ngoài bảng có {len(self.E)} hàng")
        self.ids = ids
        return self.E[ids]

    def nguoc(self, G):
        self.dE = np.zeros_like(self.E)
        np.add.at(self.dE, self.ids, G)
        if self.dem is not None:
            self.dE[self.dem] = 0
