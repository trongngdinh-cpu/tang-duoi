import heapq

def lap_lich(viec, k):
    h = [(0, i) for i in range(k)]
    giao, xong = [], 0
    for t in viec:
        ranh, i = heapq.heappop(h)
        giao.append(i)
        xong = max(xong, ranh + t)
        heapq.heappush(h, (ranh + t, i))
    return giao, xong
