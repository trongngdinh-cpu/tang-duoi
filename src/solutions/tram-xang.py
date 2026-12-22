def bat_dau(xang, ton):
    if sum(xang) < sum(ton):
        return -1
    dau = binh = 0
    for i in range(len(xang)):
        binh += xang[i] - ton[i]
        if binh < 0:
            dau, binh = i + 1, 0
    return dau
