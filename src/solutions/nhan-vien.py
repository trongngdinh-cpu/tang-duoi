class NhanVien:
    def __init__(self, ten, luong):
        self.ten = ten
        self.luong = luong

    def nhan(self):
        return self.luong


class QuanLy(NhanVien):
    def __init__(self, ten, luong, so_nguoi):
        super().__init__(ten, luong)
        self.so_nguoi = so_nguoi

    def nhan(self):
        return super().nhan() + 500 * self.so_nguoi
