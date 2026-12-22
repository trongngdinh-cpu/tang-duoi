def hoc(m, cac_lo, epoch_toi_da, kien_nhan):
    tot, ban, cho, so = float("inf"), m.chep(), 0, []
    for _ in range(epoch_toi_da):
        m.train()
        tong = mau = 0
        for lo in cac_lo():
            tong += m.buoc(lo) * len(lo)
            mau += len(lo)
        m.eval()
        v = m.cham()
        so.append((tong / mau, v))
        if v < tot:
            tot, ban, cho = v, m.chep(), 0
        else:
            cho += 1
            if cho == kien_nhan:
                break
    m.nap(ban)
    return so
