import heapq

def k_lon(luong, k):
    h = []
    for x in luong:
        if len(h) < k:
            heapq.heappush(h, x)
        elif h and x > h[0]:
            heapq.heapreplace(h, x)
    return sorted(h, reverse=True)
