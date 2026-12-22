def cac_lan_cho(toi_da, goc, tran):
    return [min(tran, goc * 2 ** i) for i in range(toi_da - 1)]
