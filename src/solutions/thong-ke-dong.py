class ThongKe:
    def __init__(self):
        self.n, self.trung_binh, self.m2 = 0, 0.0, 0.0

    def them(self, x):
        self.n += 1
        lech = x - self.trung_binh
        self.trung_binh += lech / self.n
        self.m2 += lech * (x - self.trung_binh)

    @property
    def phuong_sai(self):
        return self.m2 / self.n if self.n else 0.0
