import codecs

def chay(manh):
    d = codecs.getincrementaldecoder("utf-8")(errors="replace")
    for m in manh:
        if s := d.decode(m):
            yield s
    if s := d.decode(b"", final=True):
        yield s
