def dang_choi(kha_nang):
    if abs(sum(p for p, _ in kha_nang) - 1) > 1e-9:
        raise ValueError("các xác suất phải cộng lại bằng 1")
    tb = sum(p * x for p, x in kha_nang)
    return tb, sum(p * (x - tb) ** 2 for p, x in kha_nang)
