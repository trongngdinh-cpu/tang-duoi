class Trie:
    def __init__(self):
        self.con, self.het = {}, False  #: Các nhánh đi tiếp, và dấu hết từ.

    def them(self, tu):  #: Đi theo từng chữ, thiếu nhánh thì mở.
        nut = self
        for c in tu:
            if c not in nut.con:
                nut.con[c] = Trie()  #: Mỗi nút cũng là một `Trie`, giống cây con cũng là cây.
            nut = nut.con[c]
        nut.het = True  #: Ngoài vòng lặp: chỉ đánh dấu ở chữ cuối cùng.

    def _di(self, s):  #: Phần chung của hai hàm bên dưới: đi theo chuỗi, trả về nút tới được, hoặc `None`.
        nut = self
        for c in s:
            nut = nut.con.get(c)
            if nut is None:  #: Tắc đường.
                return None
        return nut

    def co(self, tu):
        nut = self._di(tu)
        return nut is not None and nut.het  #: Tới được **và** có từ kết thúc ở đó.

    def co_dau(self, p):
        return self._di(p) is not None  #: Chỉ cần tới được.
