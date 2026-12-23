"""Cắt file Markdown theo đề mục, mỗi đoạn mang theo đường dẫn đề mục và số dòng."""
import hashlib
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Doan:
    file: str
    muc: str          # "Chương 1 > Học phí"
    dong: int         # dòng bắt đầu, từ 1
    chu: str

    @property
    def ma(self) -> str:
        """Mã theo nội dung: đoạn không đổi thì mã không đổi, khỏi phải nhúng lại."""
        return hashlib.sha256(f"{self.file}\0{self.muc}\0{self.chu}".encode()).hexdigest()[:16]

    @property
    def de_nhung(self) -> str:
        return f"{self.muc}\n{self.chu}" if self.muc else self.chu


def cat(file: str, chu: str, toi_da: int = 180) -> list[Doan]:
    """Mỗi đoạn tối đa `toi_da` từ, không vắt qua hai đề mục, không cắt giữa khối code. Khối dài hơn thì đứng riêng."""
    ra, muc, khoi, trong_code = [], [], [], False
    dem: list[tuple[int, str]] = []

    def xong_khoi():
        if dem:
            khoi.append((dem[0][0], "\n".join(d for _, d in dem)))
            dem.clear()

    def xong_muc():
        xong_khoi()
        gom: list[str] = []
        dau = 0
        for dong, k in khoi:
            if gom and sum(len(g.split()) for g in gom) + len(k.split()) > toi_da:
                ra.append(Doan(file, " > ".join(t for _, t in muc), dau, "\n\n".join(gom)))
                gom = []
            if not gom:
                dau = dong
            gom.append(k)
        if gom:
            ra.append(Doan(file, " > ".join(t for _, t in muc), dau, "\n\n".join(gom)))
        khoi.clear()

    for i, d in enumerate(chu.splitlines(), 1):
        if d.lstrip().startswith("```"):
            trong_code = not trong_code
        m = None if trong_code else re.match(r"(#{1,6})\s+(.+)", d)
        if m:
            xong_muc()
            while muc and muc[-1][0] >= len(m[1]):
                muc.pop()
            muc.append((len(m[1]), m[2].strip(" #")))
        elif not d.strip() and not trong_code:
            xong_khoi()
        else:
            dem.append((i, d))
    xong_muc()
    return ra
