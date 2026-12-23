class Lop:
    def forward(self, x):
        raise NotImplementedError

    def __call__(self, x):  #: Nhờ `__call__` mà viết `lop(x)` được như gọi hàm. PyTorch cũng làm vậy, và thêm vài việc khác ở chỗ này.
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
            x = lop(x)  #: Đầu ra của lớp này là đầu vào của lớp sau. Cả mạng chỉ là vòng lặp này.
        return x

    def so_tham_so(self):
        return sum(lop.so_tham_so() for lop in self.lop)  #: Mỗi lớp tự biết mình có bao nhiêu tham số. Lớp ngoài chỉ hỏi rồi cộng, kể cả khi bên trong lại là một `Sequential` nữa.

    def __len__(self):
        return len(self.lop)

    def __getitem__(self, i):
        return self.lop[i]
