from collections import deque

def dem(ts):
    q, ra = deque(), []
    for t in ts:
        q.append(t)
        while q[0] < t - 59:
            q.popleft()
        ra.append(len(q))
    return ra
