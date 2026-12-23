def sinh(diem, bang, dang):
    s, buoc = "", 0
    while True:
        duoc = [i for i, t in enumerate(bang) if t and any(d.startswith(s + t) for d in dang)]  #: Chỉ giữ những token mà ghép vào vẫn còn đường đi tới một dạng hợp lệ.
        if not duoc:
            if s in dang:
                return s, buoc
            raise ValueError(f"bí ở {s!r}")
        p = diem(s)
        i = max(duoc, key=lambda i: (p[i], -i))  #: Trong số còn lại, lấy token model thích nhất. Đầu ra không thể sai dạng, vì đường sai đã bị chặn từ đầu.
        if s in dang and "" in bang and p[bang.index("")] > p[i]:  #: Đã hợp lệ và model muốn dừng thì dừng.
            return s, buoc
        s, buoc = s + bang[i], buoc + 1
