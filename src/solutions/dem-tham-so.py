def dem(co):
    n = sum(a * b + b for a, b in zip(co, co[1:]))  #: Mỗi cặp lớp liền nhau có một ma trận `a × b`, cộng `b` số bias.
    return n, 4 * n  #: Mỗi số float32 chiếm 4 byte.
