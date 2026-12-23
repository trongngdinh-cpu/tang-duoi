from collections import OrderedDict

class MauDuoi:
    def __init__(self, cham, ti_le, cho=30, toi_da=1000):
        self.cham, self.ti_le, self.cho, self.toi_da = cham, ti_le, cho, toi_da
        self.dang, self.qd, self.da_giu, self.da_bo = OrderedDict(), OrderedDict(), 0, 0

    def _quyet(self):
        c, (_, ds) = self.dang.popitem(False)
        if any(b["loi"] for b in ds):  #: Quyết định khi chuyến **đã xong**, nên chuyến lỗi và chuyến chậm luôn được giữ.
            ly_do = "loi"
        elif any(b["goc"] and b["ms"] >= self.cham for b in ds):
            ly_do = "cham"
        elif int(c[-8:], 16) % 10000 < self.ti_le * 10000:  #: Phần bình thường thì giữ theo tỉ lệ. Tính từ mã chuyến nên mọi máy chủ cùng quyết định như nhau.
            ly_do = "mau"
        else:
            ly_do = "bo"
        giu = self.qd[c] = ly_do != "bo"
        self.da_giu += giu
        self.da_bo += not giu
        if len(self.qd) > 10 * self.toi_da:
            self.qd.popitem(False)
        return c, giu, ly_do, ds

    def het_gio(self, luc):
        ra = []
        while self.dang and luc - next(iter(self.dang.values()))[0] >= self.cho:
            ra.append(self._quyet())
        return ra

    def them(self, buoc, luc):
        ra, c = self.het_gio(luc), buoc["chuyen"]
        if c in self.qd:
            if self.qd[c]:  #: Bước tới muộn thì đi theo quyết định đã có.
                ra.append((c, True, "muon", [buoc]))
            elif buoc["loi"]:
                self.qd[c] = True
                ra.append((c, True, "loi", [buoc]))
            return ra
        self.dang.setdefault(c, (luc, []))[1].append(buoc)
        if len(self.dang) > self.toi_da:  #: Quá nhiều chuyến đang chờ thì quyết sớm cho chuyến cũ nhất, để bộ nhớ không tràn.
            ra.append(self._quyet())
        return ra
