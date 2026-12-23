class Xo:
    def __init__(self, day, toc, dong_ho):
        self.day, self.toc, self.dong_ho = day, toc, dong_ho  #: Sức chứa, tốc độ chảy vào, và đồng hồ truyền từ ngoài để test được.
        self.nuoc, self.luc = day, dong_ho()  #: Lúc đầu xô đầy.

    def _chay(self):
        bay_gio = self.dong_ho()  #: Không cần chạy nền: khi nào có người hỏi mới tính xem nước đã chảy thêm bao nhiêu.
        self.nuoc, self.luc = min(self.day, self.nuoc + (bay_gio - self.luc) * self.toc), bay_gio

    def xin(self, n=1):
        if n > self.day:  #: Xin nhiều hơn sức chứa thì chờ bao lâu cũng không đủ.
            raise ValueError(f"xin {n} mà xô chỉ chứa {self.day}")
        self._chay()
        self.nuoc -= n  #: Cho phép âm: đó là phần đã hứa cho người này. Người sau sẽ phải chờ lâu hơn.
        return max(0, -self.nuoc / self.toc)  #: Số giây phải chờ để bù phần âm.

    def thu(self, n=1):  #: Bản không chờ: đủ thì lấy, không đủ thì từ chối và không trừ gì.
        self._chay()
        if self.nuoc < n:
            return False
        self.nuoc -= n
        return True
