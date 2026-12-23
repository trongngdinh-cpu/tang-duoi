def ten_lop(sv, lop, ten):
    ma = sv.get(ten)
    if ma is None:  #: `.get` có thể trả về `None`. Xử lý ngay, đừng để nó chảy xuống dưới rồi nổ ở một chỗ xa.
        return None
    ten_day_du = lop.get(ma)
    if ten_day_du is None:
        return None
    return ten_day_du.upper()  #: Tới được dòng này thì chắc chắn là chuỗi, gọi `.upper()` an toàn.
