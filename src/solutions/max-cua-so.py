from collections import deque

def lon_nhat(ds, k):
    q, ra = deque(), []
    for i, x in enumerate(ds):
        while q and ds[q[-1]] <= x:  #: Số mới lớn hơn thì các số nhỏ đứng trước nó không bao giờ còn cơ hội làm số lớn nhất nữa. Bỏ luôn.
            q.pop()
        q.append(i)
        if q[0] <= i - k:  #: Số ở đầu đã trôi ra khỏi cửa sổ thì bỏ. Cất **vị trí** chứ không cất giá trị, nhờ vậy mới biết nó còn ở trong không.
            q.popleft()
        if i >= k - 1:
            ra.append(ds[q[0]])  #: Đầu hàng luôn là số lớn nhất.
    return ra
