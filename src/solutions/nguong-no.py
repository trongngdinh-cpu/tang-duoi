def so_phan(a, lr):
    k = 1 - 2 * a * lr
    if k >= 0:
        return "êm"
    if k > -1:
        return "dao động"
    return "đứng im" if k == -1 else "nổ"
