class Doi:
    def __init__(self, v, d=0):
        self.v, self.d = v, d  #: Mỗi số mang theo đạo hàm của chính nó.

    @staticmethod
    def doi(x):
        return x if isinstance(x, Doi) else Doi(x)

    def __add__(self, khac):
        k = Doi.doi(khac)
        return Doi(self.v + k.v, self.d + k.d)  #: Đạo hàm của tổng là tổng các đạo hàm.

    def __mul__(self, khac):
        k = Doi.doi(khac)
        return Doi(self.v * k.v, self.d * k.v + self.v * k.d)  #: Quy tắc đạo hàm của tích. Viết đúng từng phép nhỏ thì công thức dài cỡ nào cũng tự ra đạo hàm.

    def __sub__(self, khac):
        return self + Doi.doi(khac) * -1

    def __rsub__(self, khac):
        return Doi.doi(khac) - self

    def __pow__(self, n):
        return Doi(self.v ** n, n * self.v ** (n - 1) * self.d) if n else Doi(1)

    __radd__, __rmul__ = __add__, __mul__  #: Để `3 + x` và `3 * x` cũng chạy được khi số thường đứng bên trái.
