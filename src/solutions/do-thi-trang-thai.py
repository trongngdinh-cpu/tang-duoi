from copy import deepcopy

class DoThi:
    def __init__(self, gop=None):
        self.gop, self.nuts, self.canhs = gop or {}, {}, {}

    def nut(self, ten, f):
        self.nuts[ten] = f

    def canh(self, tu, toi):
        self.canhs[tu] = toi

    def chay(self, dau, tt, luu=None, **kw):
        return self._di(dau, deepcopy(tt), False, luu, **kw)

    def chay_tiep(self, ban_luu, **kw):
        return self._di(ban_luu["ke"], deepcopy(ban_luu["tt"]), True, **kw)

    def _di(self, ke, tt, bo_qua, luu=None, max_buoc=25, dung_truoc=()):
        buoc = 0
        while ke is not None:
            if ke in dung_truoc and not bo_qua:
                return tt, ke
            bo_qua, buoc = False, buoc + 1
            if buoc > max_buoc:
                raise RuntimeError(f"quá {max_buoc} bước")
            for k, v in (self.nuts[ke](deepcopy(tt)) or {}).items():
                tt[k] = self.gop[k](tt[k], v) if k in self.gop and k in tt else v
            toi = self.canhs.get(ke)
            ke = toi(tt) if callable(toi) else toi
            if luu:
                luu({"tt": deepcopy(tt), "ke": ke})
        return tt, None
