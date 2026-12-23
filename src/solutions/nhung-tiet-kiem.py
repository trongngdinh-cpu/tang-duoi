import hashlib

class NhungNho:
    def __init__(self, goi, ten, lo=64):
        self.goi, self.ten, self.lo, self.kho, self.da_goi = goi, ten, lo, {}, 0

    def _khoa(self, s):
        return hashlib.sha256(f"{self.ten}\n{s}".encode()).hexdigest()  #: Tên mô hình nằm trong khóa, vì đổi mô hình thì mọi vector cũ thành vô nghĩa.

    def nhung(self, ds):
        ds = [" ".join(s.split()) for s in ds]
        thieu = [s for s in dict.fromkeys(ds) if self._khoa(s) not in self.kho]  #: Chỉ gọi cho những câu chưa có, mỗi câu một lần.
        for i in range(0, len(thieu), self.lo):
            phan = thieu[i:i + self.lo]
            for s, v in zip(phan, self.goi(phan)):
                self.kho[self._khoa(s)] = v
            self.da_goi += len(phan)
        return [self.kho[self._khoa(s)] for s in ds]
