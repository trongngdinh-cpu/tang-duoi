from collections import defaultdict

def cum(canh, vong=20):
    ke = defaultdict(lambda: defaultdict(float))
    for a, b, w in canh:
        ke[a][b] += w
        ke[b][a] += w
    if not ke:
        return [], 0.0
    k = {i: sum(h.values()) for i, h in ke.items()}
    m, c, S = sum(k.values()) / 2, {i: i for i in ke}, dict(k)
    for _ in range(vong):
        doi = False
        for i in sorted(ke):
            toi = defaultdict(float)
            for j, w in ke[i].items():
                toi[c[j]] += w  #: Từ nút này có bao nhiêu dây nối tới từng cụm.
            S[c[i]] -= k[i]
            loi = lambda C: toi[C] - k[i] * S[C] / (2 * m)  #: Lời của việc vào một cụm: số dây thật trừ đi số dây sẽ có nếu nối ngẫu nhiên.
            tot, diem = c[i], loi(c[i])
            for C in sorted(set(toi)):
                if loi(C) > diem + 1e-12:  #: Phải tốt hơn hẳn mới chuyển, để không nhảy qua nhảy lại mãi.
                    tot, diem = C, loi(C)
            doi |= tot != c[i]
            c[i] = tot
            S[tot] += k[i]
        if not doi:  #: Đi hết một vòng mà không ai chuyển thì xong.
            break
    nhom = defaultdict(list)
    for i in sorted(c):
        nhom[c[i]].append(i)
    Q = sum(sum(w for i in g for j, w in ke[i].items() if c[j] == C) / 2 / m - (S[C] / (2 * m)) ** 2 for C, g in nhom.items())
    return sorted(nhom.values(), key=lambda g: (-len(g), g[0])), round(Q, 4)
