def phan_vi(ds, p):
    if not ds:
        raise ValueError("list rỗng thì không có phân vị")
    a = sorted(ds)
    vt = p / 100 * (len(a) - 1)  #: Vị trí có thể rơi vào giữa hai phần tử.
    i = min(int(vt), len(a) - 1)
    return a[i] if i == len(a) - 1 else a[i] + (vt - i) * (a[i + 1] - a[i])  #: Rơi vào giữa thì lấy theo tỉ lệ khoảng cách tới hai bên.
