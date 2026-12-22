class Tham:
    def __init__(self, v):
        self.v, self.g = v, 0.0


class Module:
    dang_train = True

    def _di(self):
        """Đi qua mọi Tham và Module bên trong, mỗi thứ một lần, theo thứ tự được gán."""
        xem, chong = set(), [self]
        while chong:
            x = chong.pop()
            if isinstance(x, (Tham, Module)):
                if id(x) in xem:
                    continue
                xem.add(id(x))
                yield x
            con = vars(x).values() if isinstance(x, Module) else x.values() if isinstance(x, dict) else x if isinstance(x, (list, tuple)) else ()
            chong += reversed(list(con))

    def parameters(self):
        return [x for x in self._di() if isinstance(x, Tham)]

    def zero_grad(self):
        for p in self.parameters():
            p.g = 0.0

    def train(self, bat=True):
        for m in [x for x in self._di() if isinstance(x, Module)]:
            m.dang_train = bat
        return self

    def eval(self):
        return self.train(False)

    def __call__(self, *x):
        return self.forward(*x)
