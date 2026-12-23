def bat_dau(xang, ton):
    if sum(xang) < sum(ton):  #: Tổng xăng không đủ thì xuất phát ở đâu cũng thua.
        return -1
    dau = binh = 0
    for i in range(len(xang)):
        binh += xang[i] - ton[i]
        if binh < 0:  #: Cạn xăng ở đây thì mọi trạm từ `dau` tới `i` đều không xuất phát được. Thử từ trạm kế, không cần quay lại.
            dau, binh = i + 1, 0
    return dau
