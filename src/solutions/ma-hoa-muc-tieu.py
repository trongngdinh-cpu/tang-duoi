class MaHoa:
    def __init__(self, m=10):
        self.m = m

    def _ma(self, c):  #: Mã của một loại: trung bình nhãn của nó, kéo về trung bình chung. Loại chưa gặp thì ra đúng trung bình chung.
        tong, dem = self.so.get(c, (0, 0))
        return (tong + self.m * self.chung) / (dem + self.m)

    def fit_transform(self, loai, y):
        self.so, self.chung, ra = {}, sum(y) / len(y), []  #: Bảng ghi (tổng nhãn, số dòng) của từng loại, và trung bình chung.
        for c, v in zip(loai, y):
            ra.append(self._ma(c))  #: Tính mã **trước** khi cộng nhãn của dòng này vào sổ. Đảo thứ tự là rò rỉ đáp án.
            tong, dem = self.so.get(c, (0, 0))
            self.so[c] = (tong + v, dem + 1)  #: Giờ mới ghi nhãn của dòng này.
        return ra

    def transform(self, loai):  #: Dữ liệu mới thì dùng sổ đầy đủ, vì nhãn của nó chưa từng được ghi vào.
        return [self._ma(c) for c in loai]
