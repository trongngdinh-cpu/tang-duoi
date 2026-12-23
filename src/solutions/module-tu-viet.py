class Tham:
    def __init__(self, v):
        self.v, self.g = v, 0.0  #: Một tham số: giá trị và gradient.


class Module:
    dang_train = True  #: Biến của class, là giá trị mặc định cho mọi module.

    def _di(self):
        """Đi qua mọi Tham và Module bên trong, mỗi thứ một lần, theo thứ tự được gán."""
        xem, chong = set(), [self]  #: Đi bằng ngăn xếp. `xem` để một tham số dùng chung ở hai chỗ chỉ được đếm một lần.
        while chong:
            x = chong.pop()
            if isinstance(x, (Tham, Module)):
                if id(x) in xem:  #: Đã gặp rồi thì bỏ qua.
                    continue
                xem.add(id(x))
                yield x
            con = vars(x).values() if isinstance(x, Module) else x.values() if isinstance(x, dict) else x if isinstance(x, (list, tuple)) else ()  #: Con của một module là mọi thuộc tính của nó. Con của list, tuple, dict là các phần tử bên trong.
            chong += reversed(list(con))  #: Đảo lại để lấy ra đúng thứ tự được gán.

    def parameters(self):
        return [x for x in self._di() if isinstance(x, Tham)]  #: Đây là toàn bộ `model.parameters()`.

    def zero_grad(self):
        for p in self.parameters():
            p.g = 0.0

    def train(self, bat=True):
        for m in [x for x in self._di() if isinstance(x, Module)]:  #: Gạt công tắc cho mọi module con, bao nhiêu tầng cũng tới.
            m.dang_train = bat
        return self

    def eval(self):
        return self.train(False)

    def __call__(self, *x):  #: Để viết được `model(x)` thay cho `model.forward(x)`.
        return self.forward(*x)
