import re

class DoThi:
    def __init__(self, ten_khac=None):
        self.doi = {k.lower(): v for k, v in (ten_khac or {}).items()}
        self.ten, self.canh, self.vi, self.ke = {}, [], {}, {}

    def _khoa(self, t):
        t = t.strip()
        return self.doi.get(t.lower(), t).lower()

    def _nut(self, t):
        t = t.strip()
        k = self._khoa(t)
        self.ten.setdefault(k, self.doi.get(t.lower(), t))
        self.ke.setdefault(k, [])
        return k

    def them(self, a, quan_he, b, cau):
        khoa = self._nut(a), quan_he, self._nut(b)
        if khoa not in self.vi:
            self.vi[khoa] = len(self.canh)
            for x in dict.fromkeys((khoa[0], khoa[2])):
                self.ke[x].append(len(self.canh))
            self.canh.append((khoa, []))
        self.canh[self.vi[khoa]][1].append(cau)

    def nut_trong(self, hoi):
        moi = sorted([*self.ten, *(k for k in self.doi if self._khoa(k) in self.ten)], key=len, reverse=True)
        if not moi:
            return []
        mau = rf"(?<!\w)(?:{'|'.join(map(re.escape, moi))})(?!\w)"
        return list(dict.fromkeys(self.ten[self._khoa(m[0])] for m in re.finditer(mau, hoi.lower())))

    def quanh(self, nut, buoc=2, tran=50):
        lop = [self._khoa(n) for n in nut if self._khoa(n) in self.ten]
        dau, thay, ra = set(lop), set(lop), []
        for _ in range(buoc):
            moi, ids = [], set()
            for u in lop:
                if u not in dau and len(self.ke[u]) >= tran:
                    continue
                for i in self.ke[u]:
                    if i not in ra:
                        ids.add(i)
                    (a, _, b), _ = self.canh[i]
                    v = b if u == a else a
                    if v not in thay:
                        thay.add(v)
                        moi.append(v)
            ra += sorted(ids)
            lop = moi
        return [(self.ten[a], q, self.ten[b], cau) for (a, q, b), cau in (self.canh[i] for i in ra)]
