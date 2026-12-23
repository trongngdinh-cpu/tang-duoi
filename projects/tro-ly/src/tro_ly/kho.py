"""Lưu hội thoại và sổ chi tiêu vào SQLite."""
import sqlite3


def uoc(chu: str) -> int:
    """Ước lượng token cho tiếng Việt: hơi dư còn hơn thiếu."""
    return len(chu) // 2 + 4


def cat(tin: list[dict], toi_da: int) -> list[dict]:
    """Giữ những lượt gần nhất vừa ngân sách. Lượt đầu tiên giữ lại phải là của người dùng."""
    ra, con = [], toi_da
    for t in reversed(tin):
        con -= uoc(t["content"])
        if con < 0 and ra:
            break
        ra.append(t)
    ra.reverse()
    while ra and ra[0]["role"] != "user":
        ra.pop(0)
    return ra


class Kho:
    def __init__(self, duong: str = ":memory:"):
        self.db = sqlite3.connect(duong, isolation_level=None, check_same_thread=False)
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS tin(id INTEGER PRIMARY KEY, nguoi TEXT, phien TEXT, vai TEXT, chu TEXT);
            CREATE INDEX IF NOT EXISTS tin_phien ON tin(nguoi, phien, id);
            CREATE TABLE IF NOT EXISTS chi(nguoi TEXT, ngay TEXT, tien REAL, PRIMARY KEY(nguoi, ngay));""")

    def tin(self, nguoi: str, phien: str) -> list[dict]:
        return [{"role": v, "content": c} for v, c in self.db.execute("SELECT vai, chu FROM tin WHERE nguoi = ? AND phien = ? ORDER BY id", (nguoi, phien))]

    def them_luot(self, nguoi: str, phien: str, hoi: str, dap: str, ngay: str, tien: float) -> None:
        """Câu hỏi, câu trả lời và tiền vào cùng một giao dịch."""
        self.db.execute("BEGIN")
        try:
            if dap:
                self.db.executemany("INSERT INTO tin(nguoi, phien, vai, chu) VALUES (?, ?, ?, ?)", [(nguoi, phien, "user", hoi), (nguoi, phien, "assistant", dap)])
            self.db.execute("INSERT INTO chi VALUES (?, ?, ?) ON CONFLICT DO UPDATE SET tien = tien + excluded.tien", (nguoi, ngay, tien))
            self.db.execute("COMMIT")
        except BaseException:
            self.db.execute("ROLLBACK")
            raise

    def da_chi(self, nguoi: str, ngay: str) -> float:
        r = self.db.execute("SELECT tien FROM chi WHERE nguoi = ? AND ngay = ?", (nguoi, ngay)).fetchone()
        return r[0] if r else 0.0
