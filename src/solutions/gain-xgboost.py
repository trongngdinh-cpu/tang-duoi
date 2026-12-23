def cat_tot(x, g, h, lam=1.0, gamma=0.0):
    ds = sorted(zip(x, g, h), key=lambda c: c[0])
    G, H, a, b, tot = sum(g), sum(h), 0, 0, None
    diem = lambda p, q: p * p / (q + lam)  #: Điểm của một lá, `lam` làm lá có ít mẫu bớt tự tin.
    for k in range(1, len(ds)):
        a, b = a + ds[k - 1][1], b + ds[k - 1][2]
        if ds[k][0] == ds[k - 1][0]:
            continue
        gain = 0.5 * (diem(a, b) + diem(G - a, H - b) - diem(G, H)) - gamma  #: Hai lá mới tốt hơn lá cũ bao nhiêu, trừ đi `gamma` là tiền phải trả cho mỗi lần cắt.
        if gain > 0 and (tot is None or gain > tot[1]):  #: Không lời thì không cắt.
            tot = ((ds[k - 1][0] + ds[k][0]) / 2, gain)
    return tot
