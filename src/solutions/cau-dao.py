class Ngat(Exception):
    pass


class CauDao:
    def __init__(self, f, nguong, nghi, dong_ho, tinh=(Exception,)):
        self.f, self.nguong, self.nghi, self.dong_ho, self.tinh = f, nguong, nghi, dong_ho, tuple(tinh)  #: `tinh` là những loại lỗi được tính là "bên kia hỏng".
        self.hong, self.ngat_luc, self.dang_thu = 0, None, False  #: Số lần hỏng liền nhau, thời điểm ngắt, và có ai đang thử hay không.

    @property
    def trang_thai(self):
        if self.ngat_luc is None:  #: Trạng thái được **tính ra** từ thời điểm ngắt, không cần bộ hẹn giờ nào.
            return "dong"
        return "thu" if self.dong_ho() - self.ngat_luc >= self.nghi else "ngat"

    def _dong(self):
        self.hong, self.ngat_luc = 0, None

    def __call__(self, *a, **k):
        tt = self.trang_thai
        if tt == "ngat" or self.dang_thu:  #: Đang ngắt, hoặc đã có một người đang thử: từ chối ngay lập tức.
            raise Ngat("bên kia đang hỏng, thử lại sau")
        self.dang_thu = tt == "thu"
        try:
            kq = self.f(*a, **k)
        except self.tinh:
            self.hong += 1  #: Bên kia hỏng thêm một lần.
            if tt == "thu" or self.hong >= self.nguong:  #: Thử mà vẫn hỏng, hoặc hỏng đủ số lần: ngắt và bấm giờ lại.
                self.ngat_luc = self.dong_ho()
            raise
        except Exception:
            if tt == "thu":  #: Lỗi loại khác (do mình gửi sai) nghĩa là bên kia **vẫn sống**, nên đóng lại được.
                self._dong()
            raise
        else:
            self._dong()
            return kq
        finally:  #: Dù kết quả ra sao cũng nhả quyền thử.
            self.dang_thu = False
