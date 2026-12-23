def ba_so(ds):
    ds, ra = sorted(ds), []  #: Xếp trước thì hai con trỏ mới biết nên đi về phía nào.
    for i, a in enumerate(ds):
        if i and a == ds[i - 1]:  #: Số đầu tiên trùng với lần trước thì sẽ ra đúng các bộ ba cũ. Bỏ qua.
            continue
        t, p = i + 1, len(ds) - 1
        while t < p:
            s = a + ds[t] + ds[p]
            if s < 0:  #: Tổng còn thiếu thì phải lấy số lớn hơn, tức là dời con trỏ trái.
                t += 1
            elif s > 0:
                p -= 1
            else:
                ra.append([a, ds[t], ds[p]])
                t += 1
                while t < p and ds[t] == ds[t - 1]:  #: Tìm được một bộ rồi thì nhảy qua các số giống hệt, để không ghi trùng.
                    t += 1
    return ra
