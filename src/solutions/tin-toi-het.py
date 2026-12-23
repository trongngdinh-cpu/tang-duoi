import heapq

def thoi_gian(n, canh, k):
    g = {i: [] for i in range(1, n + 1)}
    for u, v, w in canh:
        g[u].append((v, w))
    xong, h = {}, [(0, k)]
    while h:
        d, u = heapq.heappop(h)
        if u in xong:  #: Máy này đã nhận tin sớm hơn qua đường khác, bản này là đồ thừa trong heap.
            continue
        xong[u] = d
        for v, w in g[u]:
            heapq.heappush(h, (d + w, v))
    return max(xong.values()) if len(xong) == n else -1  #: Máy nhận sau cùng quyết định thời gian. Thiếu máy nào thì tin không tới được.
