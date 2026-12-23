def don(ds):
    ghi = 0  #: `ghi` là chỗ tiếp theo dành cho một số khác 0.
    for i in range(len(ds)):
        if ds[i] != 0:
            ds[ghi], ds[i] = ds[i], ds[ghi]  #: Đổi chỗ chứ không chép đè, nên các số 0 tự trôi về cuối. Thứ tự các số khác 0 vẫn giữ nguyên.
            ghi += 1
    return ds
