class Vector:
    def __init__(self, so):
        self.so = list(so)

    def __repr__(self):
        return f"Vector({self.so})"

    def __add__(self, khac):
        return Vector(a + b for a, b in zip(self.so, khac.so, strict=True))  #: Trả về Vector mới, không sửa `self`. `strict=True` làm hai vector khác chiều báo lỗi ngay thay vì bị cắt cụt trong im lặng.

    def __mul__(self, k):
        return Vector(a * k for a in self.so)

    __rmul__ = __mul__  #: `3 * v` gọi `__rmul__` vì số 3 không biết nhân với Vector. Nhân đổi chỗ được nên dùng lại hàm trên.

    def __eq__(self, khac):
        if not isinstance(khac, Vector):
            return NotImplemented  #: Trả về `NotImplemented` là nói "tôi không biết so với thứ này", để Python tự quyết. Nhờ vậy `v == 5` ra `False` chứ không sập.
        return self.so == khac.so

    def __len__(self):
        return len(self.so)

    def dot(self, khac):
        return sum(a * b for a, b in zip(self.so, khac.so, strict=True))
