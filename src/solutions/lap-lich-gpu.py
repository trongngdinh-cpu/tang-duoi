import heapq

def lap_lich(viec, k):
    h = [(0, i) for i in range(k)]  #: Heap chứa cặp (giờ rảnh, số hiệu GPU). Cùng giờ rảnh thì số hiệu nhỏ ra trước.
    giao, xong = [], 0
    for t in viec:
        ranh, i = heapq.heappop(h)  #: GPU rảnh sớm nhất nhận việc kế tiếp.
        giao.append(i)
        xong = max(xong, ranh + t)
        heapq.heappush(h, (ranh + t, i))
    return giao, xong
