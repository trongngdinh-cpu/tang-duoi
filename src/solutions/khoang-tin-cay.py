def bao_cao(dung, n):
    p = dung / n
    return f"{p:.1%} ± {1.96 * (p * (1 - p) / n) ** 0.5:.1%}"  #: Khoảng 95% tin cậy. Đúng 80% trên 50 câu nghĩa là ± 11%, chưa nói được gì nhiều.
