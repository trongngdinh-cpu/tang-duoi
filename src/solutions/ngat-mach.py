class CauDao:
    def __init__(self, nguong, nghi):
        self.nguong, self.nghi, self.hong, self.luc = nguong, nghi, 0, 0

    def goi(self, viec, gio):
        if self.hong >= self.nguong and gio < self.luc + self.nghi:
            raise RuntimeError("đang ngắt")
        try:
            kq = viec()
        except Exception:
            self.hong, self.luc = self.hong + 1, gio
            raise
        self.hong = 0
        return kq
