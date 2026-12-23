def dem_nguoc(n):
    ra = []
    for i in range(n, -1, -1):  #: `range` dừng **trước** số cuối. Muốn có số 0 thì phải viết điểm dừng là -1. Bản lỗi viết 0 nên thiếu mất một số.
        ra.append(i)
    return ra
