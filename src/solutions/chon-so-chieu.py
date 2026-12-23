import numpy as np

class GiamChieu:
    def __init__(self, giu=0.95):
        self.giu = giu

    def fit(self, X):
        self.tb = X.mean(axis=0)  #: Nhớ trung bình của tập train, để dữ liệu mới cũng trừ đúng con số này.
        _, s, Vt = np.linalg.svd(X - self.tb, full_matrices=False)  #: SVD cho ra các hướng chính trong `Vt`, và độ quan trọng trong `s`. Ổn định hơn tính ma trận hiệp phương sai.
        tich = np.cumsum(s ** 2) / (s ** 2).sum()  #: Bình phương của `s` tỉ lệ với phương sai. Cộng dồn rồi chia tổng: giữ `k` hướng đầu thì được bao nhiêu phần.
        self.k = min(len(s), int(np.searchsorted(tich, self.giu - 1e-12)) + 1)  #: `searchsorted` là binary search: vị trí đầu tiên đạt mức yêu cầu. Trừ một chút để sai số làm tròn không đẩy lên thêm một chiều.
        self.truc = Vt[:self.k]
        return self

    def transform(self, X):
        return (X - self.tb) @ self.truc.T  #: Chiếu.

    def inverse(self, Z):
        return Z @ self.truc + self.tb  #: Dựng lại: ngược hai bước trên.
