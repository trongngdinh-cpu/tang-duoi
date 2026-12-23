def sinh(diem, bang, dang):
    s, buoc = "", 0
    while True:
        duoc = [i for i, t in enumerate(bang) if t and any(d.startswith(s + t) for d in dang)]
        if not duoc:
            if s in dang:
                return s, buoc
            raise ValueError(f"bí ở {s!r}")
        p = diem(s)
        i = max(duoc, key=lambda i: (p[i], -i))
        if s in dang and "" in bang and p[bang.index("")] > p[i]:
            return s, buoc
        s, buoc = s + bang[i], buoc + 1
