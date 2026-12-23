def hoc(m, cac_lo, epoch_toi_da, kien_nhan):
    tot, ban, cho, so = float("inf"), m.chep(), 0, []  #: Loss val tốt nhất, bản lưu trọng số lúc đó, số epoch đã chờ, và nhật ký.
    for _ in range(epoch_toi_da):
        m.train()  #: Bật chế độ train cho dropout, batch norm.
        tong = mau = 0
        for lo in cac_lo():
            tong += m.buoc(lo) * len(lo)  #: Nhân với cỡ lô rồi mới cộng, vì lô cuối có thể nhỏ hơn.
            mau += len(lo)
        m.eval()  #: Tắt trước khi chấm.
        v = m.cham()
        so.append((tong / mau, v))
        if v < tot:  #: Có kỷ lục mới thì lưu lại và đếm lại từ đầu.
            tot, ban, cho = v, m.chep(), 0
        else:
            cho += 1
            if cho == kien_nhan:  #: Chờ đủ lâu mà không khá hơn thì thôi.
                break
    m.nap(ban)  #: Trả model về lúc tốt nhất, không phải lúc cuối cùng.
    return so
