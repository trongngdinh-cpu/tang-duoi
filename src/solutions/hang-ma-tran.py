def hang(A):
    M, r = [[float(x) for x in h] for h in A], 0
    for c in range(len(M[0])):
        tru = max(range(r, len(M)), key=lambda i: abs(M[i][c]), default=None)
        if tru is None or abs(M[tru][c]) < 1e-9:  #: Cột này không còn số nào đáng kể, tức là không có thêm hướng mới.
            continue
        M[r], M[tru] = M[tru], M[r]
        for i in range(r + 1, len(M)):
            k = M[i][c] / M[r][c]
            M[i] = [x - k * y for x, y in zip(M[i], M[r])]  #: Khử cột này ở mọi hàng dưới, giống giải hệ phương trình bằng tay.
        r += 1  #: Mỗi trụ tìm được là một hướng độc lập.
    return r
