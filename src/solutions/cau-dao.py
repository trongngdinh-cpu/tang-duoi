class Ngat(Exception):
    pass


class CauDao:
    def __init__(self, f, nguong, nghi, dong_ho, tinh=(Exception,)):
        self.f, self.nguong, self.nghi, self.dong_ho, self.tinh = f, nguong, nghi, dong_ho, tuple(tinh)
        self.hong, self.ngat_luc, self.dang_thu = 0, None, False

    @property
    def trang_thai(self):
        if self.ngat_luc is None:
            return "dong"
        return "thu" if self.dong_ho() - self.ngat_luc >= self.nghi else "ngat"

    def _dong(self):
        self.hong, self.ngat_luc = 0, None

    def __call__(self, *a, **k):
        tt = self.trang_thai
        if tt == "ngat" or self.dang_thu:
            raise Ngat("bên kia đang hỏng, thử lại sau")
        self.dang_thu = tt == "thu"
        try:
            kq = self.f(*a, **k)
        except self.tinh:
            self.hong += 1
            if tt == "thu" or self.hong >= self.nguong:
                self.ngat_luc = self.dong_ho()
            raise
        except Exception:
            if tt == "thu":
                self._dong()
            raise
        else:
            self._dong()
            return kq
        finally:
            self.dang_thu = False
