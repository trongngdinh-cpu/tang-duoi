class Cache2:
    def __init__(self):
        self.d = {}

    def dat(self, k, v, han, gio):
        self.d[k] = (v, gio + han)  #: Cất giờ hết hạn, không cất thời gian sống, để lúc đọc chỉ phải so một lần.

    def lay(self, k, gio):
        if k not in self.d:
            return None
        v, het = self.d[k]
        if gio < het:
            return v
        del self.d[k]  #: Xóa lúc có người hỏi tới. Key không ai hỏi thì nằm lại, nên Redis thật còn quét ngẫu nhiên để dọn thêm.
        return None

    def __len__(self):
        return len(self.d)
