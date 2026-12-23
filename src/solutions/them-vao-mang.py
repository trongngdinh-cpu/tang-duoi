class MangDong:
    def __init__(self):
        self.o, self.n, self.lan_chep = [None], 0, 0  #: Mảng thật, số phần tử đang có, và bộ đếm. `len(self.o)` là sức chứa, khác với `self.n`.

    def them(self, x):
        if self.n == len(self.o):  #: Đầy.
            moi = [None] * (2 * self.n)  #: Thuê mảng gấp đôi, toàn ô trống.
            for i in range(self.n):  #: Chuyển từng món sang.
                moi[i] = self.o[i]
                self.lan_chep += 1
            self.o = moi  #: Từ giờ dùng mảng mới, mảng cũ không ai trỏ tới nên Python tự dọn.
        self.o[self.n] = x  #: Ô trống đầu tiên có số thứ tự đúng bằng số phần tử đang có.
        self.n += 1

    def lay(self, i):
        if not 0 <= i < self.n:  #: Phải tự kiểm tra với `n`, vì các ô dư vẫn tồn tại trong mảng nhưng chứa rác.
            raise IndexError(i)
        return self.o[i]

    def __len__(self):
        return self.n
