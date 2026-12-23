import numpy as np

class Nhi:
    def __init__(self, X):
        self.X, self.B = X, np.packbits(X >= 0, axis=1)  #: Mỗi chiều chỉ giữ lại dấu, còn 1 bit thay cho 32.

    def tim(self, q, top, thu):
        h = np.bitwise_count(self.B ^ np.packbits(q >= 0)).sum(axis=1)  #: Đếm số bit khác nhau, một phép tính cực rẻ.
        uv = np.argsort(h, kind="stable")[:thu]
        return uv[np.argsort(-(self.X[uv] @ q), kind="stable")[:top]]  #: Lấy dư ra một ít rồi xếp lại bằng vector đầy đủ. Vòng đầu cần nhanh, vòng sau cần đúng.
