class MangDong:
    def __init__(self):
        self.o, self.n, self.lan_chep = [None], 0, 0

    def them(self, x):
        if self.n == len(self.o):
            moi = [None] * (2 * self.n)
            for i in range(self.n):
                moi[i] = self.o[i]
                self.lan_chep += 1
            self.o = moi
        self.o[self.n] = x
        self.n += 1

    def lay(self, i):
        if not 0 <= i < self.n:
            raise IndexError(i)
        return self.o[i]

    def __len__(self):
        return self.n
