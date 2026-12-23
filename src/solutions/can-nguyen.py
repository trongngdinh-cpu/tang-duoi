def can(n):
    lo, hi = 0, n
    while lo < hi:
        giua = (lo + hi + 1) // 2  #: Cộng 1 để làm tròn **lên**. Khi còn hai số mà làm tròn xuống thì `giua` bằng `lo`, và `lo = giua` lặp mãi.
        if giua * giua <= n:
            lo = giua  #: `giua` còn hợp lệ nên phải giữ nó lại, không được cộng thêm 1.
        else:
            hi = giua - 1
    return lo
