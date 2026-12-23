def dem_mon(ds):
    ma = []
    for x in ds:
        ma.append(id(x))  #: `id` là số riêng của từng món đồ. Hai list bằng nhau vẫn có hai `id` khác nhau.
    return len(set(ma))  #: Set tự bỏ số trùng, nên đếm set là đếm số món.
