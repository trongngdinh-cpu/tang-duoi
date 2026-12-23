def tich(ds):
    ra, trai = [], 1
    for x in ds:
        ra.append(trai)  #: Ghi tích của mọi số bên **trái**, rồi mới nhân thêm số hiện tại vào.
        trai *= x
    phai = 1
    for i in range(len(ds) - 1, -1, -1):
        ra[i] *= phai  #: Lượt về nhân thêm tích của mọi số bên **phải**. Không dùng phép chia nên có số 0 vẫn đúng.
        phai *= ds[i]
    return ra
