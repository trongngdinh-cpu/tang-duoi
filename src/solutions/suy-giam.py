class Thang:
    def __init__(self, bac, dong_ho, hong=3, nghi=60):
        self.bac, self.dong_ho, self.hong, self.nghi = bac, dong_ho, hong, nghi
        self.dem, self.den, self.truoc, self.nhat_ky = [0] * len(bac), [0] * len(bac), 0, []

    def _nghi(self, i):
        return i < len(self.bac) - 1 and self.dong_ho() < self.den[i]

    def tra_loi(self, cau):
        cuoi = len(self.bac) - 1
        for i, (ten, f) in enumerate(self.bac):  #: Thử từ phương án tốt nhất xuống. Câu trả lời đơn giản hơn vẫn tốt hơn trang báo lỗi.
            if self._nghi(i):
                continue
            try:
                kq = f(cau)
            except Exception:
                if i == cuoi:  #: Bậc cuối cùng mà cũng hỏng thì mới để lỗi ra ngoài.
                    raise
                self.dem[i] += 1
                if self.dem[i] >= self.hong:
                    self.den[i] = self.dong_ho() + self.nghi  #: Hỏng nhiều lần liên tiếp thì cho nghỉ một lúc, khỏi mất công thử.
                continue
            self.dem[i] = self.den[i] = 0
            if i != self.truoc:
                self.nhat_ky.append((self.dong_ho(), "xuống" if i > self.truoc else "lên", ten))  #: Ghi lại lúc xuống và lúc lên. Chạy tạm mà không ai biết thì sẽ thành chạy tạm mãi mãi.
                self.truoc = i
            return ten, kq

    def tinh_trang(self):
        return next(ten for i, (ten, _) in enumerate(self.bac) if not self._nghi(i))
