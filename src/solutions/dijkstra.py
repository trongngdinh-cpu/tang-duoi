import heapq

def khoang_cach(g, dau):
    ra, tot, h = {}, {dau: 0}, [(0, dau)]  #: `ra` là khoảng cách đã chốt. `tot` là tốt nhất tới giờ. `h` là heap.
    while h:
        d, u = heapq.heappop(h)  #: Đỉnh gần nhất chưa chốt.
        if u in ra:  #: Số cũ còn sót trong heap, bỏ qua.
            continue
        ra[u] = d  #: Chốt. Con số này không bao giờ giảm nữa.
        for v, w in g[u].items():
            if d + w < tot.get(v, float("inf")):  #: Đi qua `u` có ngắn hơn cách tốt nhất đang biết không. Chưa biết cách nào thì coi là vô cực.
                tot[v] = d + w  #: Sửa lại và cho vào heap thêm lần nữa với số mới.
                heapq.heappush(h, (d + w, v))
    return ra
