from collections import deque

def duong_di(g, dau, dich):
    tu, q = {dau: None}, deque([dau])
    while q:
        u = q.popleft()
        if u == dich:
            ra = []
            while u is not None:
                ra.append(u)
                u = tu[u]
            return ra[::-1]
        for v in g[u]:
            if v not in tu:
                tu[v] = u
                q.append(v)
    return None
