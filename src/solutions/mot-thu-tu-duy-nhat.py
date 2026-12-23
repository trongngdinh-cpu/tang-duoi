def duy_nhat(n, truoc):
    cho, mo = [0] * n, [[] for _ in range(n)]
    for a, b in truoc:
        cho[a] += 1
        mo[b].append(a)
    q, dem = [i for i in range(n) if cho[i] == 0], 0
    while q:
        if len(q) > 1:  #: Cùng lúc có hai việc làm được thì xếp việc nào trước cũng đúng, vậy là có nhiều thứ tự.
            return False
        u = q.pop()
        dem += 1
        for v in mo[u]:
            cho[v] -= 1
            if cho[v] == 0:
                q.append(v)
    return dem == n  #: Không đủ n việc nghĩa là có vòng tròn, không có thứ tự nào cả.
