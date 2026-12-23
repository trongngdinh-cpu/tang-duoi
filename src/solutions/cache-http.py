class Cache:
    def __init__(self, lay):
        self.lay, self.d = lay, {}

    def doc(self, url, gio):
        if url in self.d and gio < self.d[url][2]:  #: Còn hạn thì trả lời luôn, không đụng tới mạng.
            return self.d[url][0]
        cu = self.d.get(url)
        ma, nd, etag, han = self.lay(url, cu[1] if cu else None)  #: Hết hạn thì hỏi máy chủ kèm mã cũ: "tôi đang có bản này, còn dùng được không?".
        if ma == 304:  #: 304 là "vẫn như cũ". Máy chủ không gửi lại nội dung, nên lấy từ bản đang giữ.
            nd = cu[0]
        self.d[url] = (nd, etag, gio + han)
        return nd
