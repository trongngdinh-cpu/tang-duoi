def phan_vi(ds, p):
    if not ds:
        raise ValueError("list rỗng thì không có phân vị")
    a = sorted(ds)
    vt = p / 100 * (len(a) - 1)
    i = min(int(vt), len(a) - 1)
    return a[i] if i == len(a) - 1 else a[i] + (vt - i) * (a[i + 1] - a[i])
