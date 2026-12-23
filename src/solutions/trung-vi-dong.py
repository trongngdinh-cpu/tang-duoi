import heapq

def trung_vi(ds):
    nho, lon, ra = [], [], []      # nho là max-heap, cất số đối  #: Hai heap chia dãy làm đôi: nửa nhỏ và nửa lớn. Trung vị luôn nằm ở hai đỉnh.
    for x in ds:
        heapq.heappush(nho, -x)
        heapq.heappush(lon, -heapq.heappop(nho))  #: Cho đi vòng qua nửa nhỏ rồi mới sang nửa lớn, để số nào cũng về đúng nửa của nó.
        if len(lon) > len(nho):  #: Giữ nửa nhỏ nhiều hơn tối đa một phần tử.
            heapq.heappush(nho, -heapq.heappop(lon))
        ra.append(-nho[0] if len(nho) > len(lon) else (lon[0] - nho[0]) / 2)
    return ra
