class Xo:
    def __init__(self, day, toc, dong_ho):
        self.day, self.toc, self.dong_ho = day, toc, dong_ho
        self.nuoc, self.luc = day, dong_ho()

    def _chay(self):
        bay_gio = self.dong_ho()
        self.nuoc, self.luc = min(self.day, self.nuoc + (bay_gio - self.luc) * self.toc), bay_gio

    def xin(self, n=1):
        if n > self.day:
            raise ValueError(f"xin {n} mà xô chỉ chứa {self.day}")
        self._chay()
        self.nuoc -= n
        return max(0, -self.nuoc / self.toc)

    def thu(self, n=1):
        self._chay()
        if self.nuoc < n:
            return False
        self.nuoc -= n
        return True
