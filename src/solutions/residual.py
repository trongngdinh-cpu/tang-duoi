class Chong:
    def __init__(self, khoi, he_so=1.0):
        self.khoi, self.he_so = khoi, he_so

    def xuoi(self, x):
        for i, k in enumerate(self.khoi):
            f = k.xuoi(x)  #: Phần sửa của khối này.
            if f.shape != x.shape:  #: Broadcasting có thể cộng được hai shape khác nhau mà không báo, nên phải tự kiểm.
                raise ValueError(f"khối {i} trả về {f.shape}, không cộng được với {x.shape}")
            x = x + self.he_so * f  #: Bản gốc cộng phần sửa.
        return x

    def nguoc(self, G):
        for k in reversed(self.khoi):  #: Đi ngược từ khối cuối.
            G = G + k.nguoc(self.he_so * G)  #: Gradient đi hai đường: đường tắt giữ nguyên, đường nhánh đi qua khối. Rồi cộng lại.
        return G
