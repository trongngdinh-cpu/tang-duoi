def chia(ds, lo, hi):
    moc, ghi = ds[hi], lo  #: Mốc là số cuối đoạn. `ghi` là ô dành cho số nhỏ tiếp theo.
    for doc in range(lo, hi):  #: Đi tới **trước** mốc.
        if ds[doc] < moc:  #: Số nhỏ thì đưa về phía trước.
            ds[ghi], ds[doc] = ds[doc], ds[ghi]  #: Đổi chỗ. Số lớn đang ở ô `ghi` bị đẩy ra sau, không sao cả.
            ghi += 1
    ds[ghi], ds[hi] = ds[hi], ds[ghi]  #: Đặt mốc vào ranh giới giữa hai nhóm.
    return ghi  #: Vị trí của mốc, để người gọi biết chia tiếp ở đâu.
