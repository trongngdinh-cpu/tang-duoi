def ghep(cau, doan, dem, C):
    chon, thay = [], set()
    for d in sorted(doan, key=lambda d: -d["diem"]):
        if d["chu"] not in thay and dem(d["chu"]) <= C:  #: Đoạn trùng thì bỏ, đoạn không vừa thì thử đoạn nhỏ hơn đứng sau.
            C -= dem(d["chu"])
            thay.add(d["chu"])
            chon.append(d)
    xep = chon[1::2] + chon[0::2][::-1]  #: Đoạn tốt nhất đặt **sát câu hỏi**, đoạn kém nằm giữa, vì model đọc kỹ nhất ở hai đầu.
    dau = "\n".join(f"[{i}] {d['chu']}" for i, d in enumerate(xep, 1))
    return (dau + "\n\n" if dau else "") + f"Câu hỏi: {cau}", [d["nguon"] for d in xep]
