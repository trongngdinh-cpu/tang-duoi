def vi_tri_chen(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] >= x:  #: Bằng nhau cũng đi sang trái, để tìm chỗ **đầu tiên** có số lớn hơn hoặc bằng x.
            hi = mid - 1
        else:
            lo = mid + 1
    return lo  #: Hết vòng lặp thì `lo` đứng đúng ở chỗ cần chèn, kể cả khi x lớn hơn mọi số.
