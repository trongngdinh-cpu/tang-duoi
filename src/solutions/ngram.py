from collections import Counter, defaultdict
from math import log

class NGram:
    def __init__(self, n, V, k=0.1):
        self.n, self.V, self.k, self.dem = n, V, k, defaultdict(Counter)  #: `defaultdict(Counter)`: ngữ cảnh nào chưa gặp thì tự có một bảng đếm rỗng.

    def _canh(self, truoc):
        return tuple(truoc[len(truoc) - self.n + 1:]) if self.n > 1 else ()  #: Lấy $n - 1$ token cuối cùng làm ngữ cảnh. Phải là tuple mới làm key của dict được.

    def hoc(self, ids):
        for i in range(self.n - 1, len(ids)):
            self.dem[self._canh(ids[:i])][ids[i]] += 1  #: "Học" chỉ là đếm.

    def xac_suat(self, truoc):
        c = self.dem.get(self._canh(truoc), Counter())  #: Dùng `get` thay vì ngoặc vuông, để chỉ **hỏi** mà không tạo thêm ô rỗng trong bảng.
        tong = sum(c.values()) + self.k * self.V
        return [(c[t] + self.k) / tong for t in range(self.V)] if tong else [1 / self.V] * self.V  #: Chưa gặp ngữ cảnh này bao giờ và cũng không làm mượt thì chia đều.

    def loss(self, ids):
        ds = [-log(self.xac_suat(ids[max(0, i - self.n):i])[ids[i]]) for i in range(self.n - 1, len(ids))]  #: Loss của từng token.
        return sum(ds) / len(ds)

    def sinh(self, truoc, dai, r):
        ra = list(truoc)
        for _ in range(dai):
            ra.append(r.choices(range(self.V), self.xac_suat(ra))[0])  #: Rút một token theo xác suất, nối vào, rồi lặp lại.
        return ra
