from collections import deque

def lon_nhat(ds, k):
    q, ra = deque(), []
    for i, x in enumerate(ds):
        while q and ds[q[-1]] <= x:
            q.pop()
        q.append(i)
        if q[0] <= i - k:
            q.popleft()
        if i >= k - 1:
            ra.append(ds[q[0]])
    return ra
