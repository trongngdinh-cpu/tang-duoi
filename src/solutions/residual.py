class Chong:
    def __init__(self, khoi, he_so=1.0):
        self.khoi, self.he_so = khoi, he_so

    def xuoi(self, x):
        for i, k in enumerate(self.khoi):
            f = k.xuoi(x)
            if f.shape != x.shape:
                raise ValueError(f"khối {i} trả về {f.shape}, không cộng được với {x.shape}")
            x = x + self.he_so * f
        return x

    def nguoc(self, G):
        for k in reversed(self.khoi):
            G = G + k.nguoc(self.he_so * G)
        return G
