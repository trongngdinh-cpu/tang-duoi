def cac_lan_cho(toi_da, goc, tran):
    return [min(tran, goc * 2 ** i) for i in range(toi_da - 1)]  #: Thử `toi_da` lần thì chỉ có `toi_da - 1` khoảng chờ ở giữa. `min` chặn để không ai phải chờ cả tiếng.
