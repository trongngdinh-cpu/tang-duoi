from collections import deque


def trung_binh_truot(nguon, k):
    cua_so = deque()  #: `deque` lấy ra ở đầu trong O(1). `list.pop(0)` thì phải dời cả dãy.
    tong = 0
    for x in nguon:
        cua_so.append(x)
        tong += x  #: Giữ sẵn tổng: thêm số mới, bớt số cũ. Khỏi cộng lại k số ở mỗi bước.
        if len(cua_so) > k:
            tong -= cua_so.popleft()
        if len(cua_so) == k:  #: Chưa đủ k số thì chưa đưa ra gì.
            yield tong / k
