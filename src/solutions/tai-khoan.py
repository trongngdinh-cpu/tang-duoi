class TaiKhoan:
    def __init__(self, chu, so_du=0):
        self.chu = chu
        self.so_du = so_du
        self.lich_su = []

    def nap(self, tien):
        if tien <= 0:
            raise ValueError("số tiền phải lớn hơn 0")
        return self._doi(tien)

    def rut(self, tien):
        if tien <= 0 or tien > self.so_du:
            raise ValueError("không rút được số tiền này")
        return self._doi(-tien)

    def _doi(self, tien):
        self.so_du += tien
        self.lich_su.append(tien)
        return self.so_du
