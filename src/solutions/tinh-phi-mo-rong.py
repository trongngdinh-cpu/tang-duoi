class TinhPhi:
    def __init__(self):
        self.ham = {}

    def dang_ky(self, loai, ham=None):
        def ghi(f):
            self.ham[loai] = f
            return f
        return ghi(ham) if ham else ghi

    def tinh(self, loai, kg):
        return self.ham[loai](kg)
