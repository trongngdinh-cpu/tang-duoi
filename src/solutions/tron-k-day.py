def tron(a, b):
    ra, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            ra.append(a[i])
            i += 1
        else:
            ra.append(b[j])
            j += 1
    return ra + a[i:] + b[j:]

def tron_k(ds):
    ds = [list(d) for d in ds]
    while len(ds) > 1:
        ds = [tron(ds[i], ds[i + 1]) if i + 1 < len(ds) else ds[i] for i in range(0, len(ds), 2)]  #: Trộn từng cặp cùng lúc, mỗi vòng số dãy còn một nửa. Trộn dồn lần lượt vào một dãy thì các số đầu bị chép đi chép lại k lần.
    return ds[0] if ds else []
