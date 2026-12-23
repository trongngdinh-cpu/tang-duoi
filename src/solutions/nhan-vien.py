class NhanVien:
    def __init__(self, ten, luong):
        self.ten = ten
        self.luong = luong

    def nhan(self):
        return self.luong


class QuanLy(NhanVien):
    def __init__(self, ten, luong, so_nguoi):
        super().__init__(ten, luong)  #: Gọi phần khởi tạo của lớp cha, khỏi viết lại hai dòng gán tên và lương.
        self.so_nguoi = so_nguoi

    def nhan(self):
        return super().nhan() + 500 * self.so_nguoi  #: Lấy cách tính của cha rồi cộng thêm. Mai mốt cha đổi công thức thì quản lý tự được hưởng.
