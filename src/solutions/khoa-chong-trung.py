class MotLan:
    def __init__(self):
        self.xong, self.dang = {}, set()

    def chay(self, ma, viec):
        if ma in self.xong:
            return self.xong[ma]
        if ma in self.dang:
            raise RuntimeError(f"{ma} đang chạy")
        self.dang.add(ma)
        try:
            self.xong[ma] = viec()
        finally:
            self.dang.discard(ma)
        return self.xong[ma]
