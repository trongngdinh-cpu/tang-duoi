def di_theo(ds):
    for i in range(len(ds) - 1):
        if ds[i][1] != ds[i + 1][0]:  #: Số cột của ma trận trước phải bằng số hàng của ma trận sau.
            return i
    return ds[0][0], ds[-1][1]  #: Mọi số ở giữa triệt tiêu, chỉ còn hai số ở hai đầu.
