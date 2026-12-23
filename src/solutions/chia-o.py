import numpy as np

class ChiMuc:
    def __init__(self, tam):
        self.tam = np.asarray(tam, dtype=float)
        self.o = [[] for _ in self.tam]
        self.X, self.da_xet = np.empty((0, self.tam.shape[1])), 0

    def them(self, X):
        dau = len(self.X)
        self.X = np.vstack([self.X, X])
        for i, x in enumerate(np.asarray(X, dtype=float)):
            self.o[int(((self.tam - x) ** 2).sum(axis=1).argmin())].append(dau + i)  #: Mỗi điểm được cất vào ô có tâm gần nó nhất.

    def tim(self, q, k, so_o):
        gan = np.argsort(((self.tam - q) ** 2).sum(axis=1), kind="stable")[:so_o]  #: Lúc tìm chỉ mở vài ô gần câu hỏi nhất. Nhanh hơn nhiều, đổi lại có thể sót hàng xóm nằm ngay bên kia ranh giới.
        ds = np.array([i for o in gan for i in self.o[o]], dtype=int)
        self.da_xet = len(ds)
        d = ((self.X[ds] - q) ** 2).sum(axis=1)
        return ds[np.argsort(d, kind="stable")[:k]].tolist()
