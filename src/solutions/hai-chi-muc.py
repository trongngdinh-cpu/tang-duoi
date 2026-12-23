class Kho:
    def __init__(self, dang):
        self.dang, self.moi, self.cu, self.da_dung = dang, None, None, set()

    def _moi_noi(self):
        return [m for m in (self.dang, self.moi, self.cu) if m is not None]

    def ghi(self, id, chu):
        self.da_dung.add(id)
        for m in self._moi_noi():
            m.ghi(id, chu)

    def xoa(self, id):
        self.da_dung.add(id)
        for m in self._moi_noi():
            m.xoa(id)

    def tim(self, q):
        return self.dang.tim(q)

    def dem(self):
        return self.dang.dem()

    def bat_dau(self, moi):
        if self.moi is not None:
            raise RuntimeError("đang dựng một kho khác")
        self.moi, self.cu, self.da_dung = moi, None, set()

    def nap(self, it):
        for id, chu in it:
            if id not in self.da_dung:
                self.moi.ghi(id, chu)

    def chuyen(self, kiem, lech=0.01):
        n = self.dang.dem()
        if abs(self.moi.dem() - n) > lech * n or not kiem(self.moi):
            return False
        self.cu, self.dang, self.moi = self.dang, self.moi, None
        return True

    def quay_lai(self):
        if self.cu is None:
            return False
        self.dang, self.cu = self.cu, self.dang
        return True

    def huy(self):
        self.moi = None
