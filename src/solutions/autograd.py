import math

class So:
    def __init__(self, v, cha=()):
        self.v, self.g, self.cha = v, 0.0, cha  #: Giá trị, gradient, và các nút tạo ra nó.
        self._nguoc = lambda: None  #: Nút do người dùng tạo thì không có cha, đi ngược tới đây là hết.

    @staticmethod
    def _doi(x):
        return x if isinstance(x, So) else So(x)  #: Cho phép viết `a + 2`: số thường được bọc lại thành `So`.

    def __add__(self, khac):
        khac = So._doi(khac)
        ra = So(self.v + khac.v, (self, khac))  #: Nút mới, nhớ hai cha.

        def nguoc():
            self.g += ra.g  #: Phép cộng: chuyển nguyên gradient cho cả hai.
            khac.g += ra.g
        ra._nguoc = nguoc
        return ra

    def __mul__(self, khac):
        khac = So._doi(khac)
        ra = So(self.v * khac.v, (self, khac))

        def nguoc():
            self.g += khac.v * ra.g  #: Phép nhân: mỗi bên nhận gradient nhân với **bên kia**.
            khac.g += self.v * ra.g
        ra._nguoc = nguoc
        return ra

    def __pow__(self, k):
        ra = So(self.v ** k, (self,))

        def nguoc():
            self.g += k * self.v ** (k - 1) * ra.g  #: Đạo hàm của lũy thừa.
        ra._nguoc = nguoc
        return ra

    def exp(self):
        ra = So(math.exp(self.v), (self,))

        def nguoc():
            self.g += ra.v * ra.g  #: Đạo hàm của $e^x$ là chính nó.
        ra._nguoc = nguoc
        return ra

    def relu(self):
        ra = So(max(0.0, self.v), (self,))

        def nguoc():
            self.g += ra.g if self.v > 0 else 0.0  #: ReLU: đang mở thì cho qua, đang đóng thì chặn.
        ra._nguoc = nguoc
        return ra

    def __neg__(self):
        return self * -1

    def __sub__(self, khac):
        return self + So._doi(khac) * -1  #: Trừ là cộng với số đối. Không cần viết thêm luật đi ngược.

    def __rsub__(self, khac):
        return So._doi(khac) - self

    def __truediv__(self, khac):
        return self * So._doi(khac) ** -1  #: Chia là nhân với lũy thừa −1. Lại dùng luật có sẵn.

    def __rtruediv__(self, khac):
        return So._doi(khac) / self

    __radd__, __rmul__ = __add__, __mul__  #: Để viết được `2 + a`, khi số thường đứng bên trái.

    def backward(self):
        thu_tu, xem, chong = [], set(), [(self, False)]  #: DFS bằng ngăn xếp tự quản, không dùng đệ quy, để đồ thị sâu hàng nghìn nút không bị `RecursionError`.
        while chong:
            n, mo = chong.pop()
            if mo:  #: Gặp lại lần hai nghĩa là mọi cha đã xử lý xong, giờ mới ghi vào thứ tự.
                thu_tu.append(n)
            elif id(n) not in xem:
                xem.add(id(n))
                chong.append((n, True))
                chong += [(c, False) for c in n.cha]
        for n in thu_tu:
            if n.cha:  #: Các nút trung gian được xóa về 0 trước khi chạy. Nút lá thì giữ, để gradient cộng dồn qua nhiều lần gọi như PyTorch.
                n.g = 0.0
        self.g = 1.0
        for n in reversed(thu_tu):  #: Đi từ loss về các tham số.
            n._nguoc()
