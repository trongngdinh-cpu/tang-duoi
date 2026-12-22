from dataclasses import dataclass, field


@dataclass
class Mon:
    ten: str
    gia: int
    so_luong: int = 1

    def tien(self):
        return self.gia * self.so_luong


@dataclass
class DonHang:
    khach: str
    mon: list = field(default_factory=list)

    def them(self, mon):
        self.mon.append(mon)

    def tong(self):
        return sum(m.tien() for m in self.mon)
