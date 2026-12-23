def thay(s, k):
    dem, trai, tot = {}, 0, 0
    for phai, c in enumerate(s):
        dem[c] = dem.get(c, 0) + 1
        while phai - trai + 1 - max(dem.values()) > k:  #: Trong đoạn, giữ lại chữ nhiều nhất và thay hết các chữ khác. Số phải thay vượt quá k thì co cửa sổ lại.
            dem[s[trai]] -= 1
            trai += 1
        tot = max(tot, phai - trai + 1)
    return tot
