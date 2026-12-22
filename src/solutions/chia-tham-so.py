def chia_lop(lop, vram):
    ra, dang = [], 0
    for i, x in enumerate(lop):
        if x > vram:
            return None
        if not ra or dang + x > vram:
            ra.append([])
            dang = 0
        ra[-1].append(i)
        dang += x
    return ra
