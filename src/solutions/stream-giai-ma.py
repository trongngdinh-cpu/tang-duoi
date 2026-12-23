import codecs

def chay(manh):
    d = codecs.getincrementaldecoder("utf-8")(errors="replace")  #: Một chữ tiếng Việt có thể dài 2 tới 3 byte và bị cắt giữa hai mảnh. Bộ giải mã này giữ phần dở lại, chờ mảnh sau.
    for m in manh:
        if s := d.decode(m):
            yield s
    if s := d.decode(b"", final=True):  #: Hết dòng mà vẫn còn phần dở thì đưa ra nốt.
        yield s
