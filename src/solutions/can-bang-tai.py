class CanBang:
    def __init__(self, may, rng, dong_ho, hong_toi_da=3, nghi=30):
        self.rng, self.dong_ho, self.hong_toi_da, self.nghi = rng, dong_ho, hong_toi_da, nghi
        self.may = {}
        for t in may:
            self.them(t)

    def them(self, ten):
        if ten in self.may:
            self.may[ten]["rut"] = False
        else:
            self.may[ten] = {"viec": 0, "hong": 0, "den": 0, "lan": 0, "rut": False, "dang_thu": False}

    def rut(self, ten):
        self.may[ten]["rut"] = True
        if not self.may[ten]["viec"]:
            del self.may[ten]

    def _tt(self, m):
        if m["rut"]:
            return "rut"
        if not m["lan"]:
            return "tot"
        return "loai" if self.dong_ho() < m["den"] else "thu"

    def trang_thai(self):
        return {t: (self._tt(m), m["viec"]) for t, m in self.may.items()}

    def chon(self):
        tt = {t: self._tt(m) for t, m in self.may.items()}
        ds = [t for t, x in tt.items() if x == "tot" or (x == "thu" and not self.may[t]["dang_thu"])]
        con = [t for t, x in tt.items() if x != "rut"]
        if not ds and con and all(tt[t] == "loai" for t in con):
            ds = con
        if not ds:
            return None
        if len(ds) == 1:
            ten = ds[0]
        else:
            a, b = self.rng.sample(ds, 2)
            ten = a if self.may[a]["viec"] <= self.may[b]["viec"] else b
        m = self.may[ten]
        m["viec"] += 1
        if tt[ten] == "thu":
            m["dang_thu"] = True
        return ten

    def xong(self, ten, ok):
        m = self.may.get(ten)
        if m is None:
            return
        m["viec"] = max(0, m["viec"] - 1)
        tt = self._tt(m)
        if tt == "rut":
            if not m["viec"]:
                del self.may[ten]
        elif tt == "tot":
            m["hong"] = 0 if ok else m["hong"] + 1
            if m["hong"] >= self.hong_toi_da:
                m["lan"] = self.nghi
                m["den"] = self.dong_ho() + m["lan"]
        elif tt == "thu" and m["dang_thu"]:
            m["dang_thu"] = False
            if ok:
                m["hong"] = m["lan"] = m["den"] = 0
            else:
                m["lan"] = min(2 * m["lan"], 16 * self.nghi)
                m["den"] = self.dong_ho() + m["lan"]
