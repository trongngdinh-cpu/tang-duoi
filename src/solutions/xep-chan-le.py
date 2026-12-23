def chan_le(ds):
    ghi = 0
    for i, x in enumerate(ds):
        if x % 2 == 0:
            ds[ghi], ds[i] = ds[i], ds[ghi]  #: Mọi thứ đứng trước `ghi` đều là số chẵn. Đây đúng là bước chia của quick sort, chỉ thay câu hỏi "nhỏ hơn mốc" bằng "là số chẵn".
            ghi += 1
    return ghi
