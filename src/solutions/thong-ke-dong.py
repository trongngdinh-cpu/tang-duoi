class ThongKe:
    def __init__(self):
        self.n, self.trung_binh, self.m2 = 0, 0.0, 0.0  #: Chỉ cần ba con số, dữ liệu dài bao nhiêu cũng vậy. `m2` là tổng bình phương độ lệch.

    def them(self, x):
        self.n += 1
        lech = x - self.trung_binh  #: Lệch so với trung bình **cũ**.
        self.trung_binh += lech / self.n  #: Trung bình nhích về phía số mới, có càng nhiều dữ liệu thì nhích càng ít.
        self.m2 += lech * (x - self.trung_binh)  #: Nhân lệch cũ với lệch **mới**, vì `trung_binh` vừa đổi. Đây là mẹo của Welford, tránh được sai số khi trừ hai số rất lớn.

    @property  #: Cho phép viết `tk.phuong_sai` không cần ngoặc.
    def phuong_sai(self):
        return self.m2 / self.n if self.n else 0.0  #: Chưa có gì thì trả về 0.
