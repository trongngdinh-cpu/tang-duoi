from collections import deque

def thu_tu(n, truoc):
    cho, mo = [0] * n, [[] for _ in range(n)]  #: `cho[v]`: còn chờ mấy môn. `mo[b]`: học xong `b` thì mở ra những môn nào.
    for a, b in truoc:  #: Muốn học `a` phải xong `b`: `a` chờ thêm một, và `b` mở ra `a`.
        cho[a] += 1
        mo[b].append(a)
    q, ra = deque(i for i in range(n) if cho[i] == 0), []  #: Bắt đầu bằng những môn không chờ ai.
    while q:
        u = q.popleft()
        ra.append(u)
        for v in mo[u]:  #: Báo cho mọi môn đang chờ `u`.
            cho[v] -= 1
            if cho[v] == 0:  #: Vừa hết phải chờ thì vào hàng, đúng một lần.
                q.append(v)
    return ra if len(ra) == n else None  #: Thiếu môn nghĩa là có vòng: những môn đó chờ lẫn nhau, không bao giờ về 0.
