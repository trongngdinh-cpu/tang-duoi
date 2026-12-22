def bao_cao(that, doan):
    if len(that) != len(doan) or not that:
        raise ValueError("hai dãy phải dài bằng nhau và không rỗng")
    n = len(that)
    e = [d - t for t, d in zip(that, doan)]
    du, tb = sum(x * x for x in e), sum(that) / n
    tong = sum((t - tb) ** 2 for t in that)
    r2 = 1 - du / tong if tong else float(du == 0)
    return {"mae": sum(map(abs, e)) / n, "rmse": (du / n) ** 0.5, "r2": r2, "lech": sum(e) / n}
