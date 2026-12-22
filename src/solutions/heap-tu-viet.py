class Heap:
    def __init__(self):
        self.a = []

    def them(self, x):
        a = self.a
        a.append(x)
        i = len(a) - 1
        while i and a[(i - 1) // 2] > a[i]:
            cha = (i - 1) // 2
            a[i], a[cha] = a[cha], a[i]
            i = cha

    def lay(self):
        a = self.a
        if not a:
            raise IndexError("heap rỗng")
        nho, cuoi = a[0], a.pop()
        if a:
            a[0], i = cuoi, 0
            while True:
                c = 2 * i + 1
                if c + 1 < len(a) and a[c + 1] < a[c]:
                    c += 1
                if c >= len(a) or a[i] <= a[c]:
                    break
                a[i], a[c] = a[c], a[i]
                i = c
        return nho

    def nho_nhat(self):
        return self.a[0]

    def __len__(self):
        return len(self.a)
