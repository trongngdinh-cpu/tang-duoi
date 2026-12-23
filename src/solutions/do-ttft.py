def do(dong, dong_ho):
    bat_dau, dau, cuoi, n = dong_ho(), None, None, 0
    for m in dong:
        if m:
            cuoi = dong_ho()
            dau = cuoi if dau is None else dau
            n += 1
        yield m
    if dau is None:
        return None, 0.0
    return round(dau - bat_dau, 3), round((n - 1) / (cuoi - dau), 3) if n > 1 and cuoi > dau else 0.0
