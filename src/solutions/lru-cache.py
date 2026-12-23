class Nut:
    def __init__(self, k=None, v=None):
        self.k, self.v, self.truoc, self.sau = k, v, None, None

class LRU:
    def __init__(self, n):
        self.n, self.d = n, {}
        self.dau, self.cuoi = Nut(), Nut()  #: Hai nút giả ở hai đầu, nhờ vậy gỡ và gắn không bao giờ phải hỏi "có phải nút đầu không".
        self.dau.sau, self.cuoi.truoc = self.cuoi, self.dau

    def _go(self, x):
        x.truoc.sau, x.sau.truoc = x.sau, x.truoc  #: Hai người đứng hai bên nắm tay nhau, nút ở giữa tự rơi ra.

    def _gan_cuoi(self, x):
        x.truoc, x.sau = self.cuoi.truoc, self.cuoi
        x.truoc.sau = x.sau.truoc = x

    def lay(self, k):  #: Dict tìm ra nút trong O(1), linked list đổi thứ tự trong O(1). Thiếu một trong hai thì có việc thành O(n).
        if k not in self.d:
            return -1
        x = self.d[k]
        self._go(x)
        self._gan_cuoi(x)  #: Vừa dùng thì chuyển về cuối. Người lâu không được dùng dồn dần về đầu.
        return x.v

    def dat(self, k, v):
        if k in self.d:
            self._go(self.d[k])
        x = self.d[k] = Nut(k, v)
        self._gan_cuoi(x)
        if len(self.d) > self.n:
            cu = self.dau.sau
            self._go(cu)
            del self.d[cu.k]  #: Nút phải nhớ cả key, để lúc bỏ nó còn biết xóa dòng nào trong dict.
