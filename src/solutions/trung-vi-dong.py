import heapq

def trung_vi(ds):
    nho, lon, ra = [], [], []      # nho là max-heap, cất số đối
    for x in ds:
        heapq.heappush(nho, -x)
        heapq.heappush(lon, -heapq.heappop(nho))
        if len(lon) > len(nho):
            heapq.heappush(nho, -heapq.heappop(lon))
        ra.append(-nho[0] if len(nho) > len(lon) else (lon[0] - nho[0]) / 2)
    return ra
