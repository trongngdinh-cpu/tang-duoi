def cat(hoi_thoai, dem, toi_da):
    n = 1 if hoi_thoai and hoi_thoai[0][0] == "system" else 0
    dau, than = hoi_thoai[:n], hoi_thoai[n:]
    con = toi_da - sum(map(dem, dau))
    for i in range(len(than)):
        if than[i][0] == "user" and sum(map(dem, than[i:])) <= con:
            return dau + than[i:]
    raise ValueError("lượt cuối cùng cũng không vừa")
