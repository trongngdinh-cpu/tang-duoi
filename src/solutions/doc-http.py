def doc_phan_hoi_http(b):
    dau, _, than = b.partition(b"\r\n\r\n")  #: Dòng trống ngăn phần đầu và phần thân. Cắt trên byte, chưa đổi ra chữ, vì phần thân có thể là ảnh.
    dong, *hs = dau.decode().split("\r\n")
    header = {k.lower(): v.strip() for k, _, v in (h.partition(":") for h in hs)}  #: Tên header không phân biệt hoa thường, nên đưa hết về chữ thường trước khi tra.
    if "content-length" in header:
        n = int(header["content-length"])
        if len(than) < n:  #: Mạng gửi từng khúc, có thể mới tới một nửa. Báo lỗi còn hơn đưa ra nội dung cụt.
            raise ValueError("chưa nhận đủ nội dung")
        than = than[:n]
    return int(dong.split(" ")[1]), header, than
