import re

def cat(van_ban, toi_da, chong=1):
    cau = [c for c in re.split(r"(?<=[.!?])\s+", van_ban.strip()) if c]
    dem = lambda ds: sum(len(c.split()) for c in ds)
    ra, dang, moi = [], [], 0
    for c in cau:
        if moi and dem(dang) + dem([c]) > toi_da:
            ra.append(" ".join(dang))
            dang, moi = dang[-chong:] if chong else [], 0
        if not moi:
            while dang and dem(dang) + dem([c]) > toi_da:
                dang.pop(0)
        dang.append(c)
        moi += 1
    return ra + [" ".join(dang)] if moi else ra
