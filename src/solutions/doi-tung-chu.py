from collections import deque

def doi_chu(dau, dich, tu_dien):
    con = set(tu_dien)
    con.discard(dau)
    q = deque([(dau, 1)])
    while q:
        t, k = q.popleft()
        if t == dich:
            return k
        for i in range(len(t)):
            for c in "abcdefghijklmnopqrstuvwxyz":
                moi = t[:i] + c + t[i + 1:]
                if moi in con:
                    con.remove(moi)
                    q.append((moi, k + 1))
    return 0
