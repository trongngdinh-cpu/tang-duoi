import math

class ChiMuc:
    def __init__(self, k1=1.5, b=0.75):
        self.k1, self.b, self.dao, self.doc, self.tong, self.stt = k1, b, {}, {}, 0, 0

    def them(self, id, tu):
        if id in self.doc:
            self.xoa(id)
        dai = sum(tu.values())
        self.doc[id] = dict(tu), dai, self.stt
        self.stt += 1
        self.tong += dai
        for t, w in tu.items():
            self.dao.setdefault(t, {})[id] = w

    def xoa(self, id):
        tu, dai, _ = self.doc.pop(id)
        self.tong -= dai
        for t in tu:
            del self.dao[t][id]
            if not self.dao[t]:
                del self.dao[t]

    def tim(self, tu, k=10):
        n, diem = len(self.doc), {}
        for t in dict.fromkeys(tu):
            co = self.dao.get(t)
            if not co:
                continue
            idf = math.log(1 + (n - len(co) + 0.5) / (len(co) + 0.5))
            for i, tf in co.items():
                diem[i] = diem.get(i, 0) + idf * tf * (self.k1 + 1) / (tf + self.k1 * (1 - self.b + self.b * self.doc[i][1] * n / self.tong))
        xep = sorted(diem, key=lambda i: (-round(diem[i], 4), self.doc[i][2]))[:k]
        return [(i, round(diem[i], 4)) for i in xep]
