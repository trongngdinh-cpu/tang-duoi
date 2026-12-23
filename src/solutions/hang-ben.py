import json

class Hang:
    def __init__(self, db, dong_ho, han=60, toi_da=5, cho=10):
        self.db, self.dong_ho, self.han, self.toi_da, self.cho = db, dong_ho, han, toi_da, cho
        db.execute("CREATE TABLE IF NOT EXISTS viec(id INTEGER PRIMARY KEY AUTOINCREMENT, khoa TEXT UNIQUE, du_lieu TEXT, tt TEXT DEFAULT 'cho', luc REAL DEFAULT 0, lan INT DEFAULT 0, loi TEXT)")  #: `khoa` là duy nhất để chống trùng. `luc` là thời điểm việc được phép nhận.

    def gui(self, du_lieu, khoa=None):
        if khoa is not None:
            co = self.db.execute("SELECT id FROM viec WHERE khoa = ?", (khoa,)).fetchone()
            if co:  #: Khóa đã có thì trả lại mã việc cũ, không tạo thêm.
                return co[0]
        return self.db.execute("INSERT INTO viec(khoa, du_lieu, luc) VALUES (?, ?, ?)", (khoa, json.dumps(du_lieu, ensure_ascii=False), self.dong_ho())).lastrowid  #: `lastrowid` là mã của dòng vừa thêm.

    def nhan(self):
        t = self.dong_ho()
        self.db.execute("UPDATE viec SET tt = 'chet', loi = 'het han' WHERE tt = 'an' AND luc <= ? AND lan >= ?", (t, self.toi_da))  #: Việc hết hạn mà đã thử đủ số lần thì cho vào hàng chết.
        r = self.db.execute("""UPDATE viec SET tt = 'an', luc = ?, lan = lan + 1
            WHERE id = (SELECT id FROM viec WHERE tt IN ('cho', 'an') AND luc <= ? ORDER BY id LIMIT 1)
            RETURNING id, lan, du_lieu""", (t + self.han, t)).fetchone()
        return r and (r[0], r[1], json.loads(r[2]))  #: Tìm và giữ việc nằm trong **một** câu SQL, nên hai worker không bao giờ nhận cùng một việc. `lan` vừa là số lần thử, vừa là "vé" chứng minh mình đang giữ việc.

    def _sua(self, dat, gia_tri, ma, ve):
        return self.db.execute(f"UPDATE viec SET {dat} WHERE id = ? AND tt = 'an' AND lan = ?", (*gia_tri, ma, ve)).rowcount == 1  #: Mọi thay đổi đều đòi đúng vé. Worker chậm chạp quay lại với vé cũ thì sửa 0 dòng.

    def xong(self, ma, ve):
        return self._sua("tt = 'xong'", (), ma, ve)

    def gia_han(self, ma, ve):
        return self._sua("luc = ?", (self.dong_ho() + self.han,), ma, ve)

    def hong(self, ma, ve, loi):
        if ve >= self.toi_da:  #: Hết lượt thì vào hàng chết, kèm lỗi cuối cùng.
            return self._sua("tt = 'chet', loi = ?", (loi,), ma, ve)
        return self._sua("tt = 'cho', loi = ?, luc = ?", (loi, self.dong_ho() + self.cho * 2 ** (ve - 1)), ma, ve)  #: Còn lượt thì hẹn lại, chờ gấp đôi mỗi lần.

    def so_lieu(self):
        d = dict(self.db.execute("SELECT tt, count(*) FROM viec GROUP BY tt"))
        return {k: d.get(k, 0) for k in ("cho", "an", "xong", "chet")}

    def chet(self):
        return [(i, json.loads(d), l) for i, d, l in self.db.execute("SELECT id, du_lieu, loi FROM viec WHERE tt = 'chet' ORDER BY id")]
