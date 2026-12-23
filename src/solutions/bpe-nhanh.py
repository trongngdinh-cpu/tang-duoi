from collections import defaultdict

def train(dem_tu, V):
    tu = [([bytes([b]) for b in t.encode()], n) for t, n in dem_tu.items()]
    dem, o_dau = defaultdict(int), defaultdict(set)

    def tinh(i, dau):
        m, n = tu[i]
        for c in zip(m, m[1:]):
            dem[c] += dau * n
            if dau > 0:
                o_dau[c].add(i)

    for i in range(len(tu)):
        tinh(i, 1)
    luat = []
    for _ in range(V - 256):
        if not dem:
            break
        nhieu = max(dem.values())
        if nhieu < 2:
            break
        a, b = min(c for c, n in dem.items() if n == nhieu)
        for i in o_dau.pop((a, b)):
            m, n = tu[i]
            tinh(i, -1)
            moi, k = [], 0
            while k < len(m):
                hai = k + 1 < len(m) and m[k] == a and m[k + 1] == b
                moi.append(a + b if hai else m[k])
                k += 1 + hai
            tu[i] = (moi, n)
            tinh(i, 1)
        dem.pop((a, b), None)
        luat.append((a, b))
    return luat
