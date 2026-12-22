def dem_cach(n):
    cot, tong, hieu = set(), set(), set()

    def dat(h):
        if h == n:
            return 1
        dem = 0
        for c in range(n):
            if c in cot or h + c in tong or h - c in hieu:
                continue
            cot.add(c); tong.add(h + c); hieu.add(h - c)
            dem += dat(h + 1)
            cot.remove(c); tong.remove(h + c); hieu.remove(h - c)
        return dem

    return dat(0)
