from collections import deque


def trung_binh_truot(nguon, k):
    cua_so = deque()
    tong = 0
    for x in nguon:
        cua_so.append(x)
        tong += x
        if len(cua_so) > k:
            tong -= cua_so.popleft()
        if len(cua_so) == k:
            yield tong / k
