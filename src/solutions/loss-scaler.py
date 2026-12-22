import numpy as np

class Scaler:
    def __init__(self, he_so=65536.0, cho=3):
        self.he_so, self.cho, self.tot = he_so, cho, 0

    def phong(self, loss):
        return loss * self.he_so

    def buoc(self, gs, chinh):
        if not all(np.isfinite(g).all() for g in gs):
            self.he_so /= 2
            self.tot = 0
            return False
        chinh([g.astype(np.float32) / np.float32(self.he_so) for g in gs])
        self.tot += 1
        if self.tot == self.cho:
            self.he_so *= 2
            self.tot = 0
        return True
