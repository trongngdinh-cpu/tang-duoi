from collections import deque

def thoi_gian(viec, truoc):
    cho, mo = {v: len(truoc.get(v, [])) for v in viec}, {v: [] for v in viec}
    for v, ds in truoc.items():
        for u in ds:
            mo[u].append(v)
    bat_dau = dict.fromkeys(viec, 0)
    q, xong, tot = deque(v for v in viec if cho[v] == 0), 0, 0
    while q:
        u = q.popleft()
        xong += 1
        het = bat_dau[u] + viec[u]  #: Việc này xong lúc nào.
        tot = max(tot, het)
        for v in mo[u]:
            bat_dau[v] = max(bat_dau[v], het)  #: Muốn bắt đầu thì phải đợi việc **xong muộn nhất** trong các việc nó cần.
            cho[v] -= 1
            if cho[v] == 0:
                q.append(v)
    return tot if xong == len(viec) else None  #: Tổng thời gian là đường dài nhất trong đồ thị, dù có bao nhiêu máy chạy song song.
