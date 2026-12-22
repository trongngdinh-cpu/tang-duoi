def tang_toc(tuan_tu, nhan):
    con = tuan_tu + (1 - tuan_tu) / nhan
    return 1 / con if con else float("inf")
