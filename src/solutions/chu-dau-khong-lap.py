def chu_dau(s):
    dem = {}
    for c in s:
        dem[c] = dem.get(c, 0) + 1  #: Lượt đầu chỉ đếm.
    for i, c in enumerate(s):
        if dem[c] == 1:  #: Lượt hai đi theo thứ tự trong chuỗi, nên chữ đầu tiên có số đếm bằng 1 chính là câu trả lời.
            return i
    return -1
