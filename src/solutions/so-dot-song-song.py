def so_ky(n, truoc):
    cho, mo = [0] * n, [[] for _ in range(n)]
    for a, b in truoc:
        cho[a] += 1
        mo[b].append(a)
    lop, ky, xong = [i for i in range(n) if cho[i] == 0], 0, 0
    while lop:
        ky, xong, sau = ky + 1, xong + len(lop), []
        for u in lop:
            for v in mo[u]:
                cho[v] -= 1
                if cho[v] == 0:
                    sau.append(v)
        lop = sau
    return ky if xong == n else -1
