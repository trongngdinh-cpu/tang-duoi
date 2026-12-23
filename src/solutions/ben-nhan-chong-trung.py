class MotLan:
    def __init__(self, lam, giu=3600):
        self.lam, self.giu, self.nho, self.dang = lam, giu, {}, set()

    def goi(self, khoa, luc, *doi_so):
        self.nho = {k: v for k, v in self.nho.items() if luc - v[1] < self.giu}
        if khoa in self.nho:
            cu, _, kq = self.nho[khoa]
            if cu != doi_so:
                raise ValueError(f"khóa {khoa!r} đã dùng cho việc khác")
            return kq
        if khoa in self.dang:
            raise RuntimeError(f"khóa {khoa!r} đang chạy dở")
        self.dang.add(khoa)
        try:
            kq = self.lam(*doi_so)
        finally:
            self.dang.discard(khoa)
        self.nho[khoa] = doi_so, luc, kq
        return kq
