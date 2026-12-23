import math
from collections import Counter

class NaiveBayes:
    def __init__(self, alpha=1.0):
        self.alpha = alpha

    def fit(self, cau, y):
        self.lop = sorted(set(y))
        self.so_cau = Counter(y)
        self.dem = {c: Counter() for c in self.lop}  #: Mỗi lớp một bảng đếm từ.
        for s, c in zip(cau, y):
            self.dem[c].update(s.lower().split())  #: `Counter.update` cộng thêm số lần xuất hiện.
        self.tu_dien = set().union(*self.dem.values())  #: Gộp mọi từ của mọi lớp.
        self.tong = {c: sum(d.values()) for c, d in self.dem.items()}
        return self

    def xac_suat(self, c):
        tu = [t for t in c.lower().split() if t in self.tu_dien]  #: Bỏ những từ chưa từng gặp ở bất cứ lớp nào, vì chúng không giúp phân biệt.
        n, V = sum(self.so_cau.values()), len(self.tu_dien)
        diem = {}
        for l in self.lop:
            mau = self.tong[l] + self.alpha * V  #: Mẫu số chung cho mọi từ của lớp này.
            diem[l] = math.log(self.so_cau[l] / n) + sum(math.log((self.dem[l][t] + self.alpha) / mau) for t in tu)  #: Log của prior cộng log của từng từ.
        cao = max(diem.values())  #: Trừ số lớn nhất trước khi `exp`.
        e = {l: math.exp(d - cao) for l, d in diem.items()}
        return {l: v / sum(e.values()) for l, v in e.items()}  #: Chia cho tổng để thành xác suất.

    def predict(self, ds):
        ra = []
        for c in ds:
            p = self.xac_suat(c)
            ra.append(max(self.lop, key=p.get))  #: Duyệt theo `self.lop` đã xếp sẵn, nên hòa điểm thì luôn chọn cùng một lớp.
        return ra
