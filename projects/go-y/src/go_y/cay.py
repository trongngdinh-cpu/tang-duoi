"""Trie, mỗi nút nhớ sẵn vài câu điểm cao nhất bên dưới nó. Gõ một chữ là đi một bước, không phải duyệt cả cây."""
from .chu import chuan, khong_dau

NHO = 20


class Nut:
    __slots__ = ("con", "dau", "cau")

    def __init__(self):
        self.con, self.dau, self.cau = {}, [], []


class Cay:
    def __init__(self):
        self.goc, self.diem = Nut(), {}

    def them(self, cau: str, diem: float) -> None:
        cau = chuan(cau)
        cu = self.diem.get(cau)
        self.diem[cau] = diem
        duong, n = [self.goc], self.goc
        for c in khong_dau(cau):
            n = n.con.setdefault(c, Nut())
            duong.append(n)
        if cu is None:
            n.cau.append(cau)
        for n in reversed(duong):  # từ lá lên gốc, để nút cha đọc được danh sách đã đúng của các con
            if cu is not None and diem < cu:
                ung = set(n.cau).union(*(x.dau for x in n.con.values()))
            else:
                ung = {*n.dau, cau}
            n.dau = sorted(ung, key=self._hang)[:NHO]

    def _hang(self, c: str):
        return -self.diem[c], c

    def di(self, dau: str) -> Nut | None:
        n = self.goc
        for c in khong_dau(dau):
            n = n.con.get(c)
            if n is None:
                return None
        return n

    def goi_y(self, dau: str, k: int = 5) -> list[str]:
        n = self.di(dau)
        if n is None:
            return []
        d = chuan(dau)
        return sorted(n.dau, key=lambda c: (not c.startswith(d), *self._hang(c)))[:k]
