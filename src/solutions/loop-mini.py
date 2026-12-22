import heapq


def chay(viec):
    dang_ngu, xong, so = [], [], 0
    for ten, g in viec.items():
        heapq.heappush(dang_ngu, (0, so, ten, g))
        so += 1
    while dang_ngu:
        gio, _, ten, g = heapq.heappop(dang_ngu)
        try:
            heapq.heappush(dang_ngu, (gio + next(g), so, ten, g))
            so += 1
        except StopIteration:
            xong.append((gio, ten))
    return xong
