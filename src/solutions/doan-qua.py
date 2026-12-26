import heapq

def doan_qua(g, dich, h):
    nguoc = {u: [] for u in g}
    for u in g:
        for v, w in g[u].items():
            nguoc[v].append((u, w))  #: Đảo chiều mọi cạnh. "Từ mọi nơi tới đích" trở thành "từ đích tới mọi nơi", chỉ cần một lần Dijkstra.
    that, hang = {}, [(0, dich)]
    while hang:
        d, u = heapq.heappop(hang)
        if u in that:
            continue
        that[u] = d  #: Quãng đường thật ngắn nhất từ `u` tới đích.
        for v, w in nguoc[u]:
            heapq.heappush(hang, (d + w, v))
    return sorted(u for u in that if h[u] > that[u])  #: Chỉ xét đỉnh tới được đích. Đỉnh khác không có quãng thật để so.
