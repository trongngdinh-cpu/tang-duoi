class BoQua:
    def __init__(self, *loai):
        self.loai = loai
        self.loi = None

    def __enter__(self):
        return self

    def __exit__(self, loai, loi, dau_vet):
        if isinstance(loi, self.loai):
            self.loi = loi
            return True
        return False
