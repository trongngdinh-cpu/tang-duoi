def ve_re(n, chuyen, dau, dich, k):
    gia = [float("inf")] * n
    gia[dau] = 0
    for _ in range(k + 1):  #: Tối đa k chặng dừng là tối đa k + 1 chuyến bay. Mỗi vòng cho phép bay thêm một chuyến.
        moi = gia[:]  #: Chép giá cũ ra rồi mới cập nhật. Sửa thẳng thì một vòng có thể bay liền hai chuyến.
        for u, v, w in chuyen:
            moi[v] = min(moi[v], gia[u] + w)
        gia = moi
    return gia[dich] if gia[dich] < float("inf") else -1
