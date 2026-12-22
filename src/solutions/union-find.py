class UF:
    def __init__(self, n):
        self.cha, self.co, self.so_nhom = list(range(n)), [1] * n, n

    def tim(self, x):
        while self.cha[x] != x:
            self.cha[x] = self.cha[self.cha[x]]
            x = self.cha[x]
        return x

    def gop(self, a, b):
        a, b = self.tim(a), self.tim(b)
        if a == b:
            return False
        if self.co[a] < self.co[b]:
            a, b = b, a
        self.cha[b] = a
        self.co[a] += self.co[b]
        self.so_nhom -= 1
        return True
