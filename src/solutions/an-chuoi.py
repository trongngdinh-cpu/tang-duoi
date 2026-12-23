def toc_do(nai, gio):
    lo, hi = 1, max(nai)  #: Chậm nhất là 1 quả mỗi giờ. Nhanh hơn nải to nhất thì cũng vô ích, vì mỗi giờ chỉ ăn một nải.
    while lo < hi:  #: Dừng khi chỉ còn đúng một ứng viên.
        v = (lo + hi) // 2
        if sum((x + v - 1) // v for x in nai) <= gio:  #: Số giờ cho nải `x` là `x / v` làm tròn **lên**. Cách viết `(x + v - 1) // v` làm tròn lên chỉ bằng số nguyên.
            hi = v  #: Kịp: `v` có thể là đáp án, nên giữ lại.
        else:
            lo = v + 1  #: Không kịp: loại `v` và mọi tốc độ thấp hơn.
    return lo  #: `lo` và `hi` đã gặp nhau.
