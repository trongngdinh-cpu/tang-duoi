def norm(v, p):
    a = [abs(x) for x in v]
    if p == 1:
        return sum(a)  #: L1 là tổng quãng đường nếu chỉ được đi dọc và đi ngang.
    if p == 2:
        return sum(x * x for x in a) ** 0.5  #: L2 là đường chim bay.
    return max(a, default=0)  #: L∞ chỉ nhìn chiều lệch nhất.
