import math
import re

class Kho:
    def __init__(self, cong_cu, ngan_sach):
        self.c, self.ngan_sach, self.nap = cong_cu, ngan_sach, []
        self.tu = {t: set(re.findall(r"\w+", f"{t} {t.replace('_', ' ')} {d['mo_ta']}".lower())) for t, d in cong_cu.items()}

    def tim(self, viec, k=3):
        hoi, n = set(re.findall(r"\w+", viec.lower())), len(self.c)
        idf = {w: math.log(1 + n / c) for w in hoi if (c := sum(w in t for t in self.tu.values()))}  #: Từ càng ít công cụ có thì càng phân biệt tốt.
        diem = {t: sum(idf[w] for w in hoi & tu) for t, tu in self.tu.items() if self.c[t]["token"] <= self.ngan_sach}
        ra = sorted((t for t in diem if diem[t] > 0), key=lambda t: (-diem[t], t))[:k]
        for t in ra:
            if t in self.nap:
                self.nap.remove(t)
            self.nap.append(t)  #: Dùng gần đây nằm cuối, lâu không dùng nằm đầu.
        while sum(self.c[t]["token"] for t in self.nap) > self.ngan_sach:  #: Quá ngân sách token thì bỏ dần từ đầu.
            self.nap.pop(0)
        return ra

    def dung(self, ten):
        if ten not in self.nap:
            return False
        self.nap.remove(ten)
        self.nap.append(ten)
        return True
