def thang(ket_qua):
    n = len(ket_qua)
    p = (ket_qua.count("A") + 0.5 * ket_qua.count("hoa")) / n
    s = (p * (1 - p) / n) ** 0.5
    return round(p, 3), round(s, 3), abs(p - 0.5) > 1.96 * s
