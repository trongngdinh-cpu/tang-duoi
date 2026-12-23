from collections import deque

def dem(ts):
    q, ra = deque(), []
    for t in ts:
        q.append(t)
        while q[0] < t - 59:  #: Bỏ các yêu cầu đã quá 60 giây. Mỗi cái vào một lần, ra một lần, nên cả bài là O(n).
            q.popleft()
        ra.append(len(q))
    return ra
