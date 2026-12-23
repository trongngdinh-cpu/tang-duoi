import heapq

def k_lon(luong, k):
    h = []  #: Heap nhỏ nhất ở đỉnh, giữ đúng k số lớn nhất. Đỉnh là người **yếu nhất** trong nhóm được giữ.
    for x in luong:
        if len(h) < k:
            heapq.heappush(h, x)
        elif h and x > h[0]:  #: Chỉ cần so với đỉnh. Lớn hơn thì thay chỗ nó.
            heapq.heapreplace(h, x)
    return sorted(h, reverse=True)  #: Bộ nhớ chỉ giữ k số, nên luồng dài một tỉ số vẫn chạy được.
