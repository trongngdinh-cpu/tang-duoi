import numpy as np

class Embedding:
    def __init__(self, V, d, dem=None, hat=0):
        self.E, self.dem = np.random.default_rng(hat).normal(0, 1, (V, d)), dem  #: Bảng `V` hàng `d` cột, và số hiệu của token đệm nếu có.
        if dem is not None:
            self.E[dem] = 0  #: Token đệm chỉ để cho đủ độ dài, nên vector của nó là 0.

    def xuoi(self, ids):
        for x in (ids.min(), ids.max()):  #: Kiểm hai đầu là đủ biết có số hiệu nào lọt ra ngoài bảng. NumPy cho phép số âm nên không tự báo lỗi.
            if not 0 <= x < len(self.E):
                raise IndexError(f"token {x} nằm ngoài bảng có {len(self.E)} hàng")
        self.ids = ids  #: Nhớ lại để lượt ngược biết sửa hàng nào.
        return self.E[ids]  #: Lấy hàng theo số hiệu. `ids` có shape gì thì kết quả có thêm một chiều `d`.

    def nguoc(self, G):
        self.dE = np.zeros_like(self.E)
        np.add.at(self.dE, self.ids, G)  #: Token xuất hiện nhiều lần thì cộng dồn đủ số lần.
        if self.dem is not None:
            self.dE[self.dem] = 0  #: Token đệm không được học.
