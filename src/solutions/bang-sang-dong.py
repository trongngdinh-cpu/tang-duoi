def cau(tieu_de, cot, hang):
    ra, dau = [], ""
    for h in hang:
        dau = h[0] or dau  #: Ô trống ở cột đầu thường là ô gộp trong bảng gốc, lấy lại tên của dòng trên.
        phan = [f"{c[:1].lower() + c[1:]} {v}" for c, v in zip(cot[1:], h[1:]) if v not in ("", "-")]  #: Gắn tên cột vào từng con số. Đứng riêng thì `12` không nói lên điều gì.
        if phan:
            ra.append((f"{tieu_de}. " if tieu_de else "") + f"{dau}: {', '.join(phan)}.")
    return ra
