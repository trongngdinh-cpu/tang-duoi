def it_nhat(ds):
    buoc = het = xa = 0
    for i in range(len(ds) - 1):
        xa = max(xa, i + ds[i])  #: Từ mọi chỗ đi qua, chỗ xa nhất tới được là đâu.
        if i == het:  #: Hết tầm của bước nhảy hiện tại thì buộc phải nhảy thêm, và chọn chỗ đưa đi xa nhất.
            buoc += 1
            het = xa
    return buoc
