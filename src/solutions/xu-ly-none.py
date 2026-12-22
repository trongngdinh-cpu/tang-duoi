def ten_lop(sv, lop, ten):
    ma = sv.get(ten)
    if ma is None:
        return None
    ten_day_du = lop.get(ma)
    if ten_day_du is None:
        return None
    return ten_day_du.upper()
