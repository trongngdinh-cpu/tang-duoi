class Lop:
    def forward(self, x):
        raise NotImplementedError

    def __call__(self, x):
        return self.forward(x)

    def so_tham_so(self):
        return 0


class Nhan(Lop):
    def __init__(self, k):
        self.k = k

    def forward(self, x):
        return [self.k * v for v in x]

    def so_tham_so(self):
        return 1


class Sequential(Lop):
    def __init__(self, *lop):
        self.lop = lop

    def forward(self, x):
        for lop in self.lop:
            x = lop(x)
        return x

    def so_tham_so(self):
        return sum(lop.so_tham_so() for lop in self.lop)

    def __len__(self):
        return len(self.lop)

    def __getitem__(self, i):
        return self.lop[i]
