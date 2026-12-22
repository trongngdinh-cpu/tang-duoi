def tim_vong(nhap):
    xong = set()

    def tham(f, duong):
        if f in duong:
            return duong[duong.index(f):] + [f]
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
