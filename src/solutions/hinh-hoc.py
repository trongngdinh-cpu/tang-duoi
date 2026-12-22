import math


class Hinh:
    def dien_tich(self):
        raise NotImplementedError

    def mo_ta(self):
        return f"{type(self).__name__} có diện tích {self.dien_tich():.2f}"


class ChuNhat(Hinh):
    def __init__(self, dai, rong):
        self.dai = dai
        self.rong = rong

    def dien_tich(self):
        return self.dai * self.rong


class Vuong(ChuNhat):
    def __init__(self, canh):
        super().__init__(canh, canh)


class Tron(Hinh):
    def __init__(self, r):
        self.r = r

    def dien_tich(self):
        return math.pi * self.r ** 2


def tong_dien_tich(ds):
    return sum(h.dien_tich() for h in ds)
