class HopThu:
    def __init__(self, kho):
        self.kho = kho

    def luu(self, ma, tin):
        with self.kho:
            self.kho.execute("INSERT INTO don VALUES (?)", (ma,))
            self.kho.execute("INSERT INTO thu (noi_dung) VALUES (?)", (tin,))

    def gui(self, ham):
        dem = 0
        for i, tin in self.kho.execute("SELECT id, noi_dung FROM thu WHERE da_gui = 0 ORDER BY id").fetchall():
            try:
                ham(tin)
            except Exception:
                break
            with self.kho:
                self.kho.execute("UPDATE thu SET da_gui = 1 WHERE id = ?", (i,))
            dem += 1
        return dem
