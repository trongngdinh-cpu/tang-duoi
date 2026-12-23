class MotNguong:
    def fit(self, x, y):
        it_nhat = len(y) + 1  #: Số lần sai ít nhất tới giờ. Bắt đầu bằng con số không cách nào đạt tới.
        for t in sorted(set(x)):  #: Thử mọi ngưỡng có thể. Chỉ cần thử ở đúng các giá trị có trong dữ liệu, vì ngưỡng nằm giữa hai giá trị thì chia y hệt.
            for d in (1, -1):  #: Thử cả hai chiều: lớn hơn ngưỡng là lớp 1, hoặc ngược lại.
                sai = sum(a != b for a, b in zip(self._doan(x, t, d), y))  #: Đếm số lần đoán khác đáp án.
                if sai < it_nhat:  #: Tốt hơn thì ghi lại cả ngưỡng lẫn chiều.
                    it_nhat, self.t, self.d = sai, t, d
        return self  #: Để viết được `MotNguong().fit(x, y).predict(...)`.

    @staticmethod  #: Hàm này không cần `self`, nên dùng được cả lúc train lẫn lúc đoán.
    def _doan(x, t, d):
        return [int((v >= t) == (d == 1)) for v in x]

    def predict(self, x):
        return self._doan(x, self.t, self.d)
