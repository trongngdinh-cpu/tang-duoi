class Stack:
    def __init__(self):
        self._do = []
        self._nho = []  #: Stack thứ hai: ở mỗi tầng ghi "số nhỏ nhất tính từ đáy lên tới đây".

    def day(self, x):
        self._do.append(x)
        self._nho.append(x if not self._nho else min(x, self._nho[-1]))  #: Nhờ ghi sẵn, hỏi số nhỏ nhất chỉ là nhìn lên đỉnh, không phải duyệt lại.

    def lay(self):
        self._nho.pop()  #: Lấy ra ở cả hai stack cùng lúc để hai bên luôn cao bằng nhau. Số nhỏ nhất cũ tự hiện ra lại.
        return self._do.pop()

    def nho_nhat(self):
        return self._nho[-1]

    def __len__(self):
        return len(self._do)
