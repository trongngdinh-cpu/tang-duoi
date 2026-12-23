class HopThu:
    def __init__(self, kho):
        self.kho = kho

    def luu(self, ma, tin):
        with self.kho:  #: Đơn và thư nằm chung một giao dịch: có đơn thì chắc chắn có thư chờ gửi, máy chết ở giữa cũng không lệch.
            self.kho.execute("INSERT INTO don VALUES (?)", (ma,))
            self.kho.execute("INSERT INTO thu (noi_dung) VALUES (?)", (tin,))

    def gui(self, ham):
        dem = 0
        for i, tin in self.kho.execute("SELECT id, noi_dung FROM thu WHERE da_gui = 0 ORDER BY id").fetchall():
            try:
                ham(tin)
            except Exception:
                break  #: Dừng ở thư đầu tiên bị lỗi để giữ đúng thứ tự. Lần sau gửi tiếp từ chỗ này.
            with self.kho:
                self.kho.execute("UPDATE thu SET da_gui = 1 WHERE id = ?", (i,))  #: Đánh dấu **sau** khi gửi xong. Máy chết đúng giữa hai dòng thì thư bị gửi hai lần, nên bên nhận phải biết chống trùng.
            dem += 1
        return dem
