import math

class CoGian:
    def __init__(self, muc, thap, cao, cho_len=0, cho_xuong=300, lech=0.1):
        self.muc, self.thap, self.cao, self.cho_len, self.cho_xuong, self.lech, self.nho = muc, thap, cao, cho_len, cho_xuong, lech, []

    def xet(self, luc, so_may, ban):
        if ban is None or abs(ban / self.muc - 1) <= self.lech + 1e-12:  #: Lệch ít thì đứng yên, để số máy không nhảy liên tục.
            muon = so_may
        else:
            muon = math.ceil(so_may * ban / self.muc - 1e-9)  #: Đang bận gấp rưỡi mức muốn thì cần số máy gấp rưỡi.
        muon = min(self.cao, max(self.thap, muon))
        gan = lambda cua_so: [m for t, m in self.nho if luc - t < cua_so] + [muon]
        if muon < so_may:
            ra = min(so_may, max(gan(self.cho_xuong)))  #: Lúc giảm thì nhìn lại vài phút vừa qua và lấy mức **cao nhất**. Thêm máy cần nhanh, bớt máy cần chậm.
        elif muon > so_may:
            ra = min(max(so_may, min(gan(self.cho_len))), so_may + max(4, so_may))
        else:
            ra = so_may
        self.nho.append((luc, muon))
        return min(self.cao, max(self.thap, ra))
