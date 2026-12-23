def tim_vong(nhap):
    xong = set()  #: Các file đã xem hết và biết chắc không dẫn vào vòng nào, khỏi xem lại.

    def tham(f, duong):
        if f in duong:  #: `duong` là đường đang đi. Gặp lại một file nằm trên chính đường này thì đã đi thành vòng.
            return duong[duong.index(f):] + [f]  #: Cắt bỏ đoạn dẫn vào, chỉ giữ phần thật sự là vòng.
        if f in xong:
            return None
        for g in nhap.get(f, []):
            vong = tham(g, duong + [f])
            if vong:
                return vong
        xong.add(f)
        return None

    for f in nhap:
        vong = tham(f, [])
        if vong:
            return vong
    return None
