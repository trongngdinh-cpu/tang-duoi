import numpy as np

class Nhi:
    def __init__(self, X):
        self.X, self.B = X, np.packbits(X >= 0, axis=1)

    def tim(self, q, top, thu):
        h = np.bitwise_count(self.B ^ np.packbits(q >= 0)).sum(axis=1)
        uv = np.argsort(h, kind="stable")[:thu]
        return uv[np.argsort(-(self.X[uv] @ q), kind="stable")[:top]]
