"""Chỉ ghi nối đuôi. RAM giữ khóa nào nằm ở byte nào, giá trị thì đọc từ đĩa khi cần."""
import os
from pathlib import Path

from .nhat_ky import DAU, doc_het, goi


class Kho:
    def __init__(self, thu_muc: Path, dong_bo: bool = True):
        self.thu_muc, self.dong_bo = Path(thu_muc), dong_bo
        self.thu_muc.mkdir(parents=True, exist_ok=True)
        self.duong = self.thu_muc / "du_lieu.log"
        self.tam.unlink(missing_ok=True)  # dọn dở dang từ lần trước thì bỏ, file chính vẫn đủ
        self._mo()

    @property
    def tam(self) -> Path:
        return self.thu_muc / "du_lieu.tam"

    def _mo(self) -> None:
        self.f = open(self.duong, "a+b")
        self.f.seek(0)
        ghi, lanh = doc_het(self.f.read())
        if lanh < self.f.tell():
            self.f.truncate(lanh)
        self.cho, self.cuoi = {}, lanh
        for k, v, vi_tri in ghi:
            if v is None:
                self.cho.pop(k, None)
            else:
                self.cho[k] = (vi_tri, len(v))

    def _ghi(self, khoa: bytes, gia_tri: bytes | None) -> None:
        self.f.write(goi(khoa, gia_tri))
        self.f.flush()
        if self.dong_bo:
            os.fsync(self.f.fileno())

    def dat(self, khoa: str, gia_tri: bytes) -> None:
        k = khoa.encode()
        self._ghi(k, gia_tri)
        self.cho[k] = (self.cuoi + DAU.size + len(k), len(gia_tri))
        self.cuoi += DAU.size + len(k) + len(gia_tri)

    def lay(self, khoa: str) -> bytes | None:
        o = self.cho.get(khoa.encode())
        if o is None:
            return None
        self.f.seek(o[0])
        return self.f.read(o[1])

    def xoa(self, khoa: str) -> bool:
        k = khoa.encode()
        if k not in self.cho:
            return False
        self._ghi(k, None)
        self.cuoi += DAU.size + len(k)
        del self.cho[k]
        return True

    def khoa(self) -> list[str]:
        return sorted(k.decode() for k in self.cho)

    def don(self) -> None:
        """Chép những gì còn sống sang file mới rồi đổi tên. Đổi tên là một thao tác trọn vẹn của hệ điều hành."""
        with open(self.tam, "wb") as f:
            for k in sorted(self.cho):
                f.write(goi(k, self.lay(k.decode())))
            f.flush()
            os.fsync(f.fileno())
        self.f.close()
        os.replace(self.tam, self.duong)
        self._mo()

    def so_lieu(self) -> dict:
        return {"khoa": len(self.cho), "byte_song": sum(DAU.size + len(k) + n for k, (_, n) in self.cho.items()), "byte_file": self.cuoi}

    def dong(self) -> None:
        self.f.close()
