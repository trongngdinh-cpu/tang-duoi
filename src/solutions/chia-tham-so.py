def chia_lop(lop, vram):
    ra, dang = [], 0
    for i, x in enumerate(lop):
        if x > vram:  #: Một lớp to hơn cả card thì cách chia này bó tay.
            return None
        if not ra or dang + x > vram:  #: Card đang dùng không còn đủ chỗ thì mở card mới. Phải giữ đúng thứ tự lớp, vì dữ liệu chảy lần lượt qua chúng.
            ra.append([])
            dang = 0
        ra[-1].append(i)
        dang += x
    return ra
