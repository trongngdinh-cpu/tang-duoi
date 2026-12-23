from dataclasses import dataclass, field


@dataclass  #: `@dataclass` tự viết `__init__`, `__repr__` và `__eq__` từ danh sách tên bên dưới.
class Mon:
    ten: str
    gia: int
    so_luong: int = 1

    def tien(self):
        return self.gia * self.so_luong


@dataclass
class DonHang:
    khach: str
    mon: list = field(default_factory=list)  #: Không được viết `mon: list = []`, vì mọi đơn hàng sẽ dùng chung một list. `default_factory` tạo list mới cho từng đơn.

    def them(self, mon):
        self.mon.append(mon)

    def tong(self):
        return sum(m.tien() for m in self.mon)
