class UF:
    def __init__(self, n):
        self.cha, self.co, self.so_nhom = list(range(n)), [1] * n, n  #: Ai là sếp của ai, mỗi nhóm có mấy người, và đang có mấy nhóm.

    def tim(self, x):
        while self.cha[x] != x:  #: Trưởng nhóm là người tự làm sếp của mình.
            self.cha[x] = self.cha[self.cha[x]]  #: Nén: bỏ qua một tầng sau mỗi bước.
            x = self.cha[x]
        return x

    def gop(self, a, b):
        a, b = self.tim(a), self.tim(b)  #: Luôn làm việc với hai **trưởng nhóm**.
        if a == b:  #: Vốn đã cùng nhóm, không làm gì.
            return False
        if self.co[a] < self.co[b]:  #: Đổi tên để `a` luôn là nhóm lớn.
            a, b = b, a
        self.cha[b] = a  #: Nhóm nhỏ nhập vào nhóm lớn.
        self.co[a] += self.co[b]  #: Chỉ cần đúng ở trưởng nhóm.
        self.so_nhom -= 1
        return True
