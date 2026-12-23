def me(viec, toi_da, cho):
    ra, mo, ds = [], None, []
    for t, v in viec:
        if ds and t > mo + cho:  #: Quá thời gian chờ thì gửi mẻ đi dù chưa đầy.
            ra.append((mo + cho, ds))
            ds = []
        if not ds:
            mo = t  #: Đồng hồ bắt đầu tính từ món đầu tiên của mẻ.
        ds.append(v)
        if len(ds) == toi_da:  #: Đầy thì gửi ngay, không đợi hết giờ.
            ra.append((t, ds))
            ds = []
    if ds:
        ra.append((mo + cho, ds))
    return ra
