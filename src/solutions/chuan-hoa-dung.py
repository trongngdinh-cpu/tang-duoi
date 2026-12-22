import numpy as np

class ChuanHoa:
    def __init__(self):
        self.tb = self.lech = None

    def fit(self, X):
        self.tb, s = X.mean(axis=0), X.std(axis=0)
        self.lech = np.where(s == 0, 1, s)
        return self

    def transform(self, X):
        if self.tb is None:
            raise RuntimeError("hãy gọi fit trước")
        if X.shape[1] != len(self.tb):
            raise ValueError(f"lúc fit có {len(self.tb)} cột, giờ có {X.shape[1]} cột")
        return (X - self.tb) / self.lech

    def fit_transform(self, X):
        return self.fit(X).transform(X)
