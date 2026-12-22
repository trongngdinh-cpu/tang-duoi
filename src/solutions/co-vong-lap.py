def co_vong(g):
    dang, xong = set(), set()

    def tham(u):
        if u in xong:
            return False
        if u in dang:
            return True
        dang.add(u)
        if any(tham(v) for v in g.get(u, [])):
            return True
        dang.remove(u)
        xong.add(u)
        return False

    return any(tham(u) for u in g)
