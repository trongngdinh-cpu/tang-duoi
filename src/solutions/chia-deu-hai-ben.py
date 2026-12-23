def chia_duoc(ds):
    tong = sum(ds)
    if tong % 2:  #: Tổng lẻ thì không bao giờ chia đều được.
        return False
    dat = {0}  #: Tập mọi tổng ghép được từ các số đã xét.
    for x in ds:
        dat |= {t + x for t in dat if t + x <= tong // 2}  #: Với mỗi số, lấy hoặc không lấy. Tổng vượt quá một nửa thì bỏ, vì không bao giờ cần tới.
    return tong // 2 in dat
