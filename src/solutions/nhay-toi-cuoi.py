def toi_duoc(ds):
    xa = 0  #: Ô xa nhất tới được tính tới lúc này.
    for i, x in enumerate(ds):
        if i > xa:  #: Đứng ở một ô không tới được: tắc ở đây.
            return False
        xa = max(xa, i + x)  #: Từ ô `i` nhảy được thêm `x` ô. Chỉ cần nhớ con số lớn nhất.
    return True  #: Đi qua hết mọi ô mà không tắc.
