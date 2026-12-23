def xoay(ds, k):
    if not ds:
        return
    k %= len(ds)  #: Xoay đúng một vòng là về chỗ cũ, nên chỉ cần phần dư. Nhờ dòng này mà `k` lớn hơn độ dài vẫn đúng.
    ds[:] = ds[len(ds) - k:] + ds[:len(ds) - k]  #: `ds[:] = ...` thay **ruột** của chính list đó, người gọi sẽ thấy. Viết `ds = ...` thì chỉ dời cái nhãn trong hàm, bên ngoài không đổi gì.
