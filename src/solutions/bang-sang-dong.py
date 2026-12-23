def cau(tieu_de, cot, hang):
    ra, dau = [], ""
    for h in hang:
        dau = h[0] or dau
        phan = [f"{c[:1].lower() + c[1:]} {v}" for c, v in zip(cot[1:], h[1:]) if v not in ("", "-")]
        if phan:
            ra.append((f"{tieu_de}. " if tieu_de else "") + f"{dau}: {', '.join(phan)}.")
    return ra
