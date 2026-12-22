def doc_phan_hoi_http(b):
    dau, _, than = b.partition(b"\r\n\r\n")
    dong, *hs = dau.decode().split("\r\n")
    header = {k.lower(): v.strip() for k, _, v in (h.partition(":") for h in hs)}
    if "content-length" in header:
        n = int(header["content-length"])
        if len(than) < n:
            raise ValueError("chưa nhận đủ nội dung")
        than = than[:n]
    return int(dong.split(" ")[1]), header, than
