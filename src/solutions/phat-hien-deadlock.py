def ket(giu, cho):
    ra = []
    for dau in cho:
        x = dau
        for _ in range(len(cho)):
            x = giu.get(cho.get(x))  #: `cho.get(x)` là khóa mà x đang chờ, `giu.get(...)` là người đang giữ khóa đó. Mỗi vòng đi thêm một bước: ai đang chặn người này?
            if x is None or x == dau:  #: Tới người không chờ ai thì không kẹt. Quay về đúng người xuất phát thì là vòng tròn.
                break
        if x == dau:
            ra.append(dau)
    return sorted(ra)
