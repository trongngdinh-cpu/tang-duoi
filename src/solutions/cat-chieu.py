import numpy as np

def cd(x):
    return x / np.maximum(np.linalg.norm(x, axis=-1, keepdims=True), 1e-12)


class HaiVong:
    def __init__(self, X, m):
        self.m, self.to = m, cd(np.asarray(X, dtype=np.float32))
        self.nho = cd(np.asarray(X)[:, :m]).astype(np.float32)

    def tim(self, q, k, thu):
        s = self.nho @ cd(q[:self.m]).astype(np.float32)
        uv = np.argpartition(-s, thu - 1)[:thu] if thu < len(s) else np.arange(len(s))
        d = self.to[uv] @ cd(q)
        return [(int(uv[i]), round(float(d[i]), 4)) for i in np.argsort(-d, kind="stable")[:k]]

    def trung(self, Q, k, thu):
        n = len(self.to)
        return round(float(np.mean([len({i for i, _ in self.tim(q, k, thu)} & {i for i, _ in self.tim(q, k, n)}) / k for q in Q])), 3)
