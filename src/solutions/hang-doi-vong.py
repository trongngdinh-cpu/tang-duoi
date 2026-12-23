class HangDoi:
    def __init__(self, suc_chua):
        self.o = [None] * suc_chua  #: Mảng cố định, không bao giờ nới.
        self.dau = self.n = 0  #: Người đầu ở ô 0, chưa có ai.

    def them(self, x):
        if self.n == len(self.o):  #: Đầy thì từ chối, không ghi đè người đang chờ.
            return False
        self.o[(self.dau + self.n) % len(self.o)] = x  #: Ô ngay sau người cuối cùng, vòng lại nếu quá đuôi mảng.
        self.n += 1
        return True

    def lay(self):
        if self.n == 0:  #: Lấy từ hàng rỗng là lỗi của người gọi.
            raise IndexError("hàng rỗng")
        x = self.o[self.dau]  #: Người đứng đầu.
        self.dau = (self.dau + 1) % len(self.o)  #: Dời biển "đầu hàng" sang ô kế. Không ai phải nhúc nhích.
        self.n -= 1  #: Bớt một người.
        return x

    def __len__(self):
        return self.n
