def chia_thung(ds, so):
    lo, hi = min(ds), max(ds)
    dem = [0] * so
    for x in ds:
        k = int((x - lo) / (hi - lo) * so)  #: Số này đi được bao nhiêu phần của đoạn, nhân với số thùng, bỏ phần lẻ.
        dem[min(k, so - 1)] += 1  #: Riêng số lớn nhất ra đúng `so`, một thùng không có thật. Kéo về thùng cuối.
    return dem
