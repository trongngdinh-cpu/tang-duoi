import heapq

DICH = (1, 2, 3, 4, 5, 6, 7, 8, 0)
XA = [[0 if so == 0 else abs(i // 3 - (so - 1) // 3) + abs(i % 3 - (so - 1) % 3) for so in range(9)] for i in range(9)]  #: Tính sẵn: số `so` đang ở ô `i` thì cách chỗ của nó mấy ô. Ô trống không tính, nếu tính sẽ đoán quá.
KE = [[j for j in (i - 3, i + 3, i - 1, i + 1) if 0 <= j < 9 and (i // 3 == j // 3 or i % 3 == j % 3)] for i in range(9)]

def xep(ban):
    so = [x for x in ban if x]
    if sum(a > b for i, a in enumerate(so) for b in so[i + 1:]) % 2:  #: Số cặp ngược là số lẻ thì không bao giờ về đích được. Không có dòng này thì phải đi hết 181 440 thế mới dám nói không.
        return -1
    g = {ban: 0}
    h = [(sum(XA[i][x] for i, x in enumerate(ban)), 0, ban)]
    while h:
        f, am, b = heapq.heappop(h)
        d = -am  #: Để số âm trong heap: cùng f thì lấy thế đi được **xa** hơn trước, vì nó gần đích hơn.
        if b == DICH:
            return d
        if d > g[b]:
            continue
        o = b.index(0)
        for j in KE[o]:
            x, m = b[j], list(b)
            m[o], m[j] = x, 0
            m = tuple(m)
            if d + 1 < g.get(m, 99):
                g[m] = d + 1
                heapq.heappush(h, (f + 1 - XA[j][x] + XA[o][x], -d - 1, m))  #: Chỉ một ô số đổi chỗ, nên sửa lời đoán của riêng nó thay vì cộng lại cả tám.
