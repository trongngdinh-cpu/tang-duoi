from collections import Counter

class Bang:
    def __init__(self, viec, giu=60, toi_da=3):
        self.viec, self.han, self.toi_da = viec, giu, toi_da
        self.giu, self.hong, self.kq = {}, Counter(), {}

    def _don(self, luc):
        for t in [t for t, (_, h) in self.giu.items() if h <= luc]:  #: Quá hạn mà không báo gì thì coi như người nhận đã chết, việc được trả lại bảng.
            del self.giu[t]
            self.hong[t] += 1

    def _chet(self, t):
        return t not in self.kq and (self.hong[t] >= self.toi_da or any(self._chet(c) for c in self.viec[t]))  #: Hỏng quá nhiều lần thì bỏ. Việc nào phụ thuộc vào nó cũng coi như bỏ.

    def _tt(self, t):
        if t in self.kq:
            return "xong"
        if self._chet(t):
            return "chet"
        if t in self.giu:
            return "dang"
        return "ranh" if all(c in self.kq for c in self.viec[t]) else "cho"

    def _cua(self, ai, ten, luc):
        self._don(luc)
        return ten in self.giu and self.giu[ten][0] == ai  #: Chỉ người **đang giữ** việc mới được nộp. Người cũ tỉnh lại nộp muộn thì bị từ chối.

    def nhan(self, ai, luc):
        self._don(luc)
        t = next((t for t in self.viec if self._tt(t) == "ranh"), None)
        if t is not None:
            self.giu[t] = ai, luc + self.han
        return t

    def gia_han(self, ai, ten, luc):
        if not self._cua(ai, ten, luc):
            return False
        self.giu[ten] = ai, luc + self.han  #: Còn sống thì báo để được giữ tiếp.
        return True

    def nop(self, ai, ten, kq, luc):
        if not self._cua(ai, ten, luc):
            return False
        del self.giu[ten]
        self.kq[ten] = kq
        return True

    def tra(self, ai, ten, luc):
        if not self._cua(ai, ten, luc):
            return False
        del self.giu[ten]
        self.hong[ten] += 1
        return True

    def tinh_trang(self, luc):
        self._don(luc)
        return {t: self._tt(t) for t in self.viec}
