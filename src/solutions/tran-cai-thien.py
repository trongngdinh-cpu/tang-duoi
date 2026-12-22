from collections import Counter

def uu_tien(loi, tong, cong):
    ra = []
    for loai, so in Counter(loi).items():
        if loai in cong:
            diem = so / tong * 100
            ra.append((loai, diem, diem / cong[loai]))
    return sorted(ra, key=lambda r: (-r[2], r[0]))
