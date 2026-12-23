def xep_mau(ds):
    dau, i, cuoi = 0, 0, len(ds) - 1  #: Ba vùng: trước `dau` toàn 0, sau `cuoi` toàn 2, đoạn từ `dau` tới `i` toàn 1.
    while i <= cuoi:
        if ds[i] == 0:
            ds[dau], ds[i] = ds[i], ds[dau]
            dau, i = dau + 1, i + 1  #: Thứ đổi về chắc chắn là 1, vì đoạn đó đã xem rồi, nên `i` đi tiếp được.
        elif ds[i] == 2:
            ds[cuoi], ds[i] = ds[i], ds[cuoi]
            cuoi -= 1  #: Ở đây `i` **đứng yên**: thứ vừa đổi về từ cuối chưa ai xem.
        else:
            i += 1
    return ds
