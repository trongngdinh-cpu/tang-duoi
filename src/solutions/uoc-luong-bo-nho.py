def bo_nho(tham_so, byte, che_do, kich_hoat=0):
    n = tham_so * byte
    if che_do != "chay":
        n = 2 * n + kich_hoat  #: Train thì cần thêm chỗ cho gradient, to bằng trọng số, và các giá trị trung gian.
    if che_do == "adam":
        n += 8 * tham_so + (4 * tham_so if byte < 4 else 0)  #: Adam nhớ hai số float32 cho mỗi tham số. Train ở float16 thì còn giữ thêm một bản trọng số float32.
    return round(n / 1e9, 2)
