class Vector:
    def __init__(self, so):
        self.so = list(so)

    def __repr__(self):
        return f"Vector({self.so})"

    def __add__(self, khac):
        return Vector(a + b for a, b in zip(self.so, khac.so, strict=True))

    def __mul__(self, k):
        return Vector(a * k for a in self.so)

    __rmul__ = __mul__

    def __eq__(self, khac):
        if not isinstance(khac, Vector):
            return NotImplemented
        return self.so == khac.so

    def __len__(self):
        return len(self.so)

    def dot(self, khac):
        return sum(a * b for a, b in zip(self.so, khac.so, strict=True))
