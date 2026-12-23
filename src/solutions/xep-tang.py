def xep(cau, nho, lon, chac, nguong):
    ra, tong, len_lon = [], 0, 0
    for c in cau:
        try:
            t, tien = nho(c)
            tong += tien
            du = chac(c, t) >= nguong  #: Model nhỏ làm trước, rồi có một bước kiểm xem có đủ chắc không.
        except Exception:
            du = False
        if not du:
            t, tien = lon(c)  #: Không chắc thì hỏi model lớn. Lần hỏi model nhỏ vẫn phải trả tiền, nên phải cộng vào.
            tong += tien
            len_lon += 1
        ra.append(t)
    return ra, round(tong, 6), round(len_lon / max(len(cau), 1), 3)
