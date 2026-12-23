"""Chỉ mục trong SQLite, cập nhật từng phần: chỉ nhúng cái mới, xóa cái đã mất."""
import json
import sqlite3
from pathlib import Path

import numpy as np

from .cat import Doan, cat


class ChiMuc:
    def __init__(self, duong, nhung, ten_nhung: str):
        """`nhung(list chữ)` trả về mảng (n, d). Đổi `ten_nhung` là đổi không gian vector, phải nhúng lại hết."""
        self.db, self.nhung = sqlite3.connect(duong, isolation_level=None), nhung
        self.db.executescript("CREATE TABLE IF NOT EXISTS doan(ma TEXT PRIMARY KEY, file TEXT, muc TEXT, dong INT, chu TEXT, v BLOB); CREATE TABLE IF NOT EXISTS cau_hinh(k TEXT PRIMARY KEY, v TEXT)")
        cu = self.db.execute("SELECT v FROM cau_hinh WHERE k = 'nhung'").fetchone()
        if cu and json.loads(cu[0]) != ten_nhung:
            self.db.execute("DELETE FROM doan")
        self.db.execute("INSERT OR REPLACE INTO cau_hinh VALUES ('nhung', ?)", (json.dumps(ten_nhung),))

    def cap_nhat(self, thu_muc: Path, lo: int = 32) -> dict:
        moi = {d.ma: d for f in sorted(Path(thu_muc).rglob("*.md")) for d in cat(f.relative_to(thu_muc).as_posix(), f.read_text(encoding="utf-8"))}
        co = {m for m, in self.db.execute("SELECT ma FROM doan")}
        them, bo = [d for m, d in moi.items() if m not in co], co - moi.keys()
        vec = []
        for i in range(0, len(them), lo):
            v = np.asarray(self.nhung([d.de_nhung for d in them[i:i + lo]]), np.float32)
            vec += list(v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9))
        self.db.execute("BEGIN")
        try:
            self.db.executemany("DELETE FROM doan WHERE ma = ?", [(m,) for m in bo])
            self.db.executemany("INSERT INTO doan VALUES (?, ?, ?, ?, ?, ?)", [(d.ma, d.file, d.muc, d.dong, d.chu, v.tobytes()) for d, v in zip(them, vec)])
            self.db.executemany("UPDATE doan SET dong = ? WHERE ma = ? AND dong <> ?", [(d.dong, m, d.dong) for m, d in moi.items() if m in co])
            self.db.execute("COMMIT")
        except BaseException:
            self.db.execute("ROLLBACK")
            raise
        return {"them": len(them), "bo": len(bo), "giu": len(moi) - len(them)}

    def doc(self) -> tuple[list[Doan], np.ndarray]:
        r = self.db.execute("SELECT file, muc, dong, chu, v FROM doan ORDER BY file, dong").fetchall()
        return [Doan(*x[:4]) for x in r], np.array([np.frombuffer(x[4], np.float32) for x in r], np.float32).reshape(len(r), -1)
