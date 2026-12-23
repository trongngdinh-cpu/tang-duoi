import numpy as np

class Kho:
    def __init__(self, d):
        self.d, self.o, self.M = d, {}, None  #: `o` giữ id → (vector, thông tin). `M` là bảng ghép sẵn để nhân cho nhanh.

    def __len__(self):
        return len(self.o)

    def them(self, id, v, **meta):
        v = np.asarray(v, float)
        n = np.linalg.norm(v)
        if v.shape != (self.d,) or n == 0:  #: Sai số chiều hoặc vector 0 thì báo ngay lúc thêm, đừng để tới lúc tìm.
            raise ValueError(f"cần vector khác 0, dài {self.d}")
        self.o.pop(id, None)  #: Id đã có thì thay thế, và đưa xuống cuối.
        self.o[id], self.M = (v / n, meta), None  #: Cất vector đã chuẩn hóa. Bảng ghép cũ không còn đúng nên bỏ đi.

    def xoa(self, id):
        del self.o[id]
        self.M = None

    def tim(self, q, k=5, nguong=-1.0, loc=None):
        if not self.o:
            return []
        if self.M is None:  #: Chỉ ghép lại bảng khi cần tìm.
            self.M, self.ids = np.array([v for v, _ in self.o.values()]), list(self.o)
        q = np.asarray(q, float)
        s = self.M @ (q / np.linalg.norm(q))  #: Cosine với mọi vector trong một phép nhân.
        if loc:  #: Lọc theo thông tin kèm theo: cái nào không đạt thì điểm âm vô cùng.
            s = np.where([loc(m) for _, m in self.o.values()], s, -np.inf)
        tt = np.argsort(-s, kind="stable")[:k]  #: Lấy `k` điểm cao nhất, hòa thì giữ thứ tự thêm vào.
        return [(self.ids[i], round(float(s[i]), 4), self.o[self.ids[i]][1]) for i in tt if s[i] >= nguong and np.isfinite(s[i])]
