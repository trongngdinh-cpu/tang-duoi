from collections import deque

def thu_tu(n, truoc):
    cho, mo = [0] * n, [[] for _ in range(n)]
    for a, b in truoc:
        cho[a] += 1
        mo[b].append(a)
    q, ra = deque(i for i in range(n) if cho[i] == 0), []
    while q:
        u = q.popleft()
        ra.append(u)
        for v in mo[u]:
            cho[v] -= 1
            if cho[v] == 0:
                q.append(v)
    return ra if len(ra) == n else None
