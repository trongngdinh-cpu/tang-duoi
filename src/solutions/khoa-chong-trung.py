class MotLan:
    def __init__(self):
        self.xong, self.dang = {}, set()  #: Kết quả của những mã đã làm xong, và những mã đang làm dở.

    def chay(self, ma, viec):
        if ma in self.xong:  #: Mã cũ: trả lại đúng kết quả cũ, không làm lại.
            return self.xong[ma]
        if ma in self.dang:  #: Người kia đang làm dở mà lời gọi thứ hai đã tới. Từ chối, đừng làm song song.
            raise RuntimeError(f"{ma} đang chạy")
        self.dang.add(ma)  #: Đánh dấu **trước khi** làm.
        try:
            self.xong[ma] = viec()  #: Chỉ cất khi thành công. Hỏng thì không cất, để lần sau được thử lại.
        finally:  #: Thành công hay hỏng cũng gỡ dấu, nếu không mã đó bị kẹt mãi.
            self.dang.discard(ma)
        return self.xong[ma]
