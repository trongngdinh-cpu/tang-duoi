def noi_re(n, canh):
    cha = list(range(n))

    def tim(x):
        while cha[x] != x:
            cha[x] = cha[cha[x]]
            x = cha[x]
        return x

    tong, con = 0, n - 1
    for a, b, gia in sorted(canh, key=lambda c: c[2]):  #: Xét đường rẻ trước. Đây là thuật toán Kruskal, một cách tham lam có chứng minh là đúng.
        x, y = tim(a), tim(b)
        if x != y:  #: Hai thành phố đã đi tới nhau được rồi thì thêm đường này chỉ tốn tiền.
            cha[x] = y
            tong, con = tong + gia, con - 1
    return tong if con == 0 else -1  #: Nối n thành phố cần đúng n - 1 đường. Thiếu thì có thành phố bị cô lập.
