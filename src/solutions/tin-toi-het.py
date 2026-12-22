import heapq

def thoi_gian(n, canh, k):
    g = {i: [] for i in range(1, n + 1)}
    for u, v, w in canh:
        g[u].append((v, w))
    xong, h = {}, [(0, k)]
    while h:
        d, u = heapq.heappop(h)
        if u in xong:
            continue
        xong[u] = d
        for v, w in g[u]:
            heapq.heappush(h, (d + w, v))
    return max(xong.values()) if len(xong) == n else -1
