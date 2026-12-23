from bisect import bisect_left

class Histogram:
    def __init__(self, vach):
        if any(a >= b for a, b in zip(vach, vach[1:])) or not vach:  #: Vạch không tăng dần thì binary search bên dưới sẽ sai.
            raise ValueError("vạch phải tăng dần")
        self.vach, self.dem, self.tong = list(vach), [0] * (len(vach) + 1), 0  #: Có `n` vạch thì có `n + 1` ngăn, ngăn cuối là "lớn hơn mọi vạch".

    def ghi(self, x, n=1):
        self.dem[bisect_left(self.vach, x)] += n  #: Binary search tìm ngăn, rồi tăng một ô đếm.
        self.tong += x * n

    def pv(self, q):
        can, truoc = q * sum(self.dem), 0  #: Cần người thứ bao nhiêu, và đã đi qua bao nhiêu người.
        for i, n in enumerate(self.dem):
            if n and truoc + n >= can:
                if i == len(self.vach):  #: Rơi vào ngăn cuối thì không biết trần, đành trả về vạch lớn nhất.
                    return self.vach[-1]
                tren = self.vach[i]
                duoi = self.vach[i - 1] if i else min(0, tren)
                return round(duoi + (tren - duoi) * (can - truoc) / n, 6)  #: Chia đều bên trong ngăn.
            truoc += n
        return None if not truoc else self.vach[-1]

    def _moi(self, dem, tong):
        h = Histogram(self.vach)
        h.dem, h.tong = dem, tong
        return h

    def __add__(self, khac):  #: Cộng hai histogram là cộng từng ô đếm. Chỉ đúng khi cùng vạch.
        if self.vach != khac.vach:
            raise ValueError("hai histogram khác vạch")
        return self._moi([a + b for a, b in zip(self.dem, khac.dem)], self.tong + khac.tong)

    def duoi(self, x):
        if x not in self.vach:  #: Ở giữa hai vạch thì không biết chính xác, nên không trả lời bừa.
            raise ValueError("chỉ biết chính xác ở các vạch")
        n = sum(self.dem)
        return sum(self.dem[:self.vach.index(x) + 1]) / n if n else 1.0

    def tru(self, cu):  #: Số liệu của năm phút vừa rồi = số hiện tại trừ số năm phút trước. Số bị giảm nghĩa là máy vừa khởi động lại.
        if any(a < b for a, b in zip(self.dem, cu.dem)):
            return self._moi(list(self.dem), self.tong)
        return self._moi([a - b for a, b in zip(self.dem, cu.dem)], self.tong - cu.tong)
