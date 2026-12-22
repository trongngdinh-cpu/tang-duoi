import heapq

def khoang_cach(g, dau):
    ra, tot, h = {}, {dau: 0}, [(0, dau)]
    while h:
        d, u = heapq.heappop(h)
        if u in ra:
            continue
        ra[u] = d
        for v, w in g[u].items():
            if d + w < tot.get(v, float("inf")):
                tot[v] = d + w
                heapq.heappush(h, (d + w, v))
    return ra
