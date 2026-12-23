import re

def lay(con, cha, dem, C):
    nhom = {}
    for c in con:
        nhom.setdefault(c["cha"], []).append(c)  #: Gom các con trúng theo cha.

    def diem(cs):
        d = [c["diem"] for c in cs]
        return max(d) + 0.1 * (sum(d) - max(d))  #: Điểm của cha: con tốt nhất, cộng thưởng nhỏ cho các con khác cũng trúng.

    def cua_so(chu, c, C):  #: Cha quá dài thì lấy một cửa sổ các câu quanh đứa con tốt nhất.
        cau, tu = [], 0
        for m in re.finditer(r"(?<=[.!?])\s+", chu):
            cau.append((tu, m.start()))
            tu = m.end()
        cau.append((tu, len(chu)))
        d, e = c["vi_tri"]
        trong = [i for i, (x, y) in enumerate(cau) if x < e and y > d]  #: Những câu mà đứa con nằm lên.
        a, b = trong[0], trong[-1]
        ghep = lambda a, b: " ".join(chu[x:y] for x, y in cau[a:b + 1])
        if dem(ghep(a, b)) > C:  #: Riêng chỗ đó đã quá dài thì chịu.
            return None
        phia = [(0, 1), (-1, 0)]
        while phia:  #: Nới lần lượt ra sau rồi ra trước, mỗi lần một câu, tới khi hết chỗ hoặc hết câu.
            for p in list(phia):
                x, y = a + p[0], b + p[1]
                if x >= 0 and y < len(cau) and dem(ghep(x, y)) <= C:
                    a, b = x, y
                else:
                    phia.remove(p)
        return ghep(a, b)

    ra = []
    for id, cs in sorted(nhom.items(), key=lambda x: -diem(x[1])):  #: Cha điểm cao được xếp trước.
        chu, du = cha[id], True
        if dem(chu) > C:
            chu, du = cua_so(chu, max(cs, key=lambda c: c["diem"]), C), False
            if chu is None:
                continue
        C -= dem(chu)  #: Trừ dần vào ngân sách.
        ra.append({"cha": id, "chu": chu, "con": [c["id"] for c in cs], "du": du})
    return ra
