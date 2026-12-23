def kiem(model, dau_vao, phep):
    goc = []
    for x in dau_vao:
        try:
            goc.append((x, model(x)))
        except Exception:
            pass
    ra = {}
    for ten, (doi, so) in phep.items():
        n, vp = 0, []
        for x, y in goc:
            z = doi(x)  #: Không biết đáp án đúng là gì cũng không sao. Chỉ cần biết đổi đầu vào **thế này** thì đầu ra phải đổi thế nào.
            if z == x:  #: Phép đổi không làm thay đổi gì thì không tính là một lần thử.
                continue
            n += 1
            try:
                dung = so(y, model(z))
            except Exception:
                dung = False
            if not dung:
                vp.append((x, z))
        ra[ten] = len(vp), n, min(vp, key=lambda p: len(str(p[0]))) if vp else None  #: Trả kèm ví dụ hỏng ngắn nhất, dễ đọc nhất.
    return ra
