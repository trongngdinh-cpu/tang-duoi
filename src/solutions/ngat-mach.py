class CauDao:
    def __init__(self, nguong, nghi):
        self.nguong, self.nghi, self.hong, self.luc = nguong, nghi, 0, 0

    def goi(self, viec, gio):
        if self.hong >= self.nguong and gio < self.luc + self.nghi:  #: Đã hỏng đủ số lần và chưa hết giờ nghỉ: báo lỗi ngay, không gọi sang bên đang ốm nữa.
            raise RuntimeError("đang ngắt")
        try:
            kq = viec()
        except Exception:
            self.hong, self.luc = self.hong + 1, gio  #: Ghi lại lúc hỏng gần nhất. Hết giờ nghỉ mà thử lại vẫn hỏng thì giờ nghỉ tính lại từ đây.
            raise
        self.hong = 0  #: Một lần thành công là coi như bên kia đã khỏe, đếm lại từ 0.
        return kq
