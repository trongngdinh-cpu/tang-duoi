import math


class Hinh:
    def dien_tich(self):
        raise NotImplementedError  #: Class cha không biết tính diện tích của "một hình nào đó".

    def mo_ta(self):  #: Viết một lần ở class cha, mọi hình đều dùng được, vì nó gọi `self.dien_tich()`.
        return f"{type(self).__name__} có diện tích {self.dien_tich():.2f}"


class ChuNhat(Hinh):  #: Chỉ viết phần riêng: có cạnh nào, tính diện tích ra sao.
    def __init__(self, dai, rong):
        self.dai = dai
        self.rong = rong

    def dien_tich(self):
        return self.dai * self.rong


class Vuong(ChuNhat):  #: Hình vuông **là một** hình chữ nhật, nên kế thừa hợp lý.
    def __init__(self, canh):
        super().__init__(canh, canh)  #: Đưa cùng một số cho cả dài lẫn rộng. `dien_tich` có sẵn từ cha, không viết lại.


class Tron(Hinh):  #: Kế thừa thẳng từ `Hinh`, vì hình tròn không phải là chữ nhật.
    def __init__(self, r):
        self.r = r

    def dien_tich(self):
        return math.pi * self.r ** 2  #: `** 2` là bình phương.


def tong_dien_tich(ds):
    return sum(h.dien_tich() for h in ds)  #: Không hỏi "đây là hình gì". Thêm hình tam giác sau này thì dòng này không phải sửa.
