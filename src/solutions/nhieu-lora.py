from collections import OrderedDict

class PhucVu:
    def __init__(self, W, toi_da):
        self.W, self.toi_da, self.dia, self.nho, self.nap = W, toi_da, {}, OrderedDict(), 0

    def them(self, ten, A, B, he_so):
        self.dia[ten] = A, B, he_so

    def _lay(self, ten):
        if ten in self.nho:
            self.nho.move_to_end(ten)
        else:
            self.nho[ten] = self.dia[ten]
            self.nap += 1
            if len(self.nho) > self.toi_da:
                self.nho.popitem(last=False)
        return self.dia[ten]

    def chay(self, x, ten):
        y = x @ self.W
        for t in dict.fromkeys(ten):
            if t is not None:
                A, B, s = self._lay(t)
                i = [k for k, u in enumerate(ten) if u == t]
                y[i] += s * (x[i] @ A.T) @ B.T
        return y
