def tim_ma_tran(truoc, sau):
    (a, c), (b, d) = truoc
    det = a * d - b * c
    if det == 0:
        return None
    nguoc = [[d / det, -b / det], [-c / det, a / det]]
    (s0, s2), (s1, s3) = sau
    S = [[s0, s1], [s2, s3]]
    return [[sum(S[i][k] * nguoc[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
