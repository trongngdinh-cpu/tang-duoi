class Stack:
    def __init__(self):
        self._do = []
        self._nho = []

    def day(self, x):
        self._do.append(x)
        self._nho.append(x if not self._nho else min(x, self._nho[-1]))

    def lay(self):
        self._nho.pop()
        return self._do.pop()

    def nho_nhat(self):
        return self._nho[-1]

    def __len__(self):
        return len(self._do)
