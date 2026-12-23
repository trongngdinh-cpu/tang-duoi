from collections import Counter

def gop(ids, cap, moi):
    ra, i = [], 0
    while i < len(ids):
        if i + 1 < len(ids) and (ids[i], ids[i + 1]) == cap:
            ra.append(moi)
            i += 2
        else:
            ra.append(ids[i])
            i += 1
    return ra

class Tokenizer:
    def __init__(self):
        self.luat = {}

    def train(self, chu, V):
        ids = list(chu.encode())
        self.luat = {}
        for moi in range(256, V):
            dem = Counter(zip(ids, ids[1:]))
            if not dem:
                break
            cap = min(dem, key=lambda c: (-dem[c], c))
            if dem[cap] < 2:
                break
            ids = gop(ids, cap, moi)
            self.luat[cap] = moi

    def ma_hoa(self, s):
        ids = list(s.encode())
        while len(ids) > 1:
            cap = min(zip(ids, ids[1:]), key=lambda c: self.luat.get(c, float("inf")))
            if cap not in self.luat:
                break
            ids = gop(ids, cap, self.luat[cap])
        return ids

    def giai_ma(self, ids):
        bang = {i: bytes([i]) for i in range(256)}
        for (a, b), moi in sorted(self.luat.items(), key=lambda x: x[1]):
            if a in bang and b in bang:
                bang[moi] = bang[a] + bang[b]
        return b"".join(bang[i] for i in ids).decode(errors="replace")
