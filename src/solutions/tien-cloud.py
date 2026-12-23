import math

def so(luot_thang, giay, gb, gia):
    moi_luot, gbs = gia["trieu_luot"] / 1e6, giay * gb
    may = max(1, math.ceil(luot_thang / gia["luot_moi_may"])) * gia["may"]  #: Thuê máy: trả theo số máy, bận hay rảnh cũng trả.
    sv = luot_thang * moi_luot + max(0, luot_thang * gbs - gia["mien_phi"]) * gia["gb_giay"]  #: Serverless: trả theo số lượt và thời gian chạy, có một phần miễn phí.
    M, n0 = gia["may"], gia["mien_phi"] / gbs if gbs else math.inf
    doc = moi_luot + gbs * gia["gb_giay"]
    if moi_luot and M / moi_luot <= n0:  #: Tìm số lượt mà hai bên bằng tiền. Dưới mức này thì serverless rẻ hơn.
        hoa = M / moi_luot
    elif doc and n0 < math.inf:
        hoa = (M + gia["mien_phi"] * gia["gb_giay"]) / doc
    else:
        hoa = None
    return "may" if may < sv else "serverless", round(may, 2), round(sv, 2), None if hoa is None else math.floor(hoa + 1e-9)
