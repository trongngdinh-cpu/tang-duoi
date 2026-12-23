class XungDot(Exception):
    pass


XOA = object()


class GiaoDich:
    def __init__(self, kho):
        self.kho, self.moc, self.sua, self.het = kho, kho.hien, {}, False
        kho.dang_mo.append(self)

    def _con(self):
        if self.het:
            raise RuntimeError("giao dịch đã kết thúc")

    def _ket(self):
        self._con()
        self.het = True
        self.kho.dang_mo.remove(self)

    def doc(self, k):
        self._con()
        if k in self.sua:
            v = self.sua[k]
        else:
            v = next((v for s, v in reversed(self.kho.ban.get(k, [])) if s <= self.moc), XOA)
        return None if v is XOA else v

    def ghi(self, k, v):
        self._con()
        self.sua[k] = v

    def xoa(self, k):
        self.ghi(k, XOA)

    def huy(self):
        self._ket()

    def xong(self):
        self._ket()
        ban = self.kho.ban
        if any(ban.get(k) and ban[k][-1][0] > self.moc for k in self.sua):
            raise XungDot("có người sửa trước")
        if self.sua:
            self.kho.hien += 1
            for k, v in self.sua.items():
                ban.setdefault(k, []).append((self.kho.hien, v))


class Kho:
    def __init__(self, dau=None):
        self.hien, self.dang_mo = 0, []
        self.ban = {k: [(0, v)] for k, v in (dau or {}).items()}

    def mo(self):
        return GiaoDich(self)

    def don(self):
        moc, truoc = min((g.moc for g in self.dang_mo), default=self.hien), self.so_ban()
        for k in list(self.ban):
            ds = self.ban[k]
            i = max((j for j, (s, _) in enumerate(ds) if s <= moc), default=0)
            ds = ds[i:]
            if ds[0][1] is XOA and ds[0][0] <= moc:
                ds = ds[1:]
            if ds:
                self.ban[k] = ds
            else:
                del self.ban[k]
        return truoc - self.so_ban()

    def so_ban(self):
        return sum(map(len, self.ban.values()))
