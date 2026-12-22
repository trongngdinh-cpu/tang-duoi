class HangDoi:
    def __init__(self, suc_chua):
        self.o = [None] * suc_chua
        self.dau = self.n = 0

    def them(self, x):
        if self.n == len(self.o):
            return False
        self.o[(self.dau + self.n) % len(self.o)] = x
        self.n += 1
        return True

    def lay(self):
        if self.n == 0:
            raise IndexError("hàng rỗng")
        x = self.o[self.dau]
        self.dau = (self.dau + 1) % len(self.o)
        self.n -= 1
        return x

    def __len__(self):
        return self.n
