class Lru:
    def __init__(self, toi_da, mau, rng):
        self.toi_da, self.mau, self.rng = toi_da, mau, rng
        self.v, self.dung, self.luc = {}, {}, 0

    def lay(self, k):
        self.luc += 1
        if k in self.v:
            self.dung[k] = self.luc
        return self.v.get(k)

    def dat(self, k, v):
        self.luc += 1
        bo = None
        if k not in self.v and len(self.v) >= self.toi_da:
            ds = sorted(self.v)
            bo = min(self.rng.sample(ds, min(self.mau, len(ds))), key=self.dung.get)  #: Lấy vài khóa ngẫu nhiên rồi bỏ cái lâu không dùng nhất trong đó. Không phải giữ cả hàng đúng thứ tự, mà kết quả gần như tốt bằng.
            del self.v[bo], self.dung[bo]
        self.v[k], self.dung[k] = v, self.luc
        return bo
