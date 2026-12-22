import heapq

def do_met(cao):
    m, n = len(cao), len(cao[0])
    chot, h = set(), [(0, 0, 0)]
    while h:
        d, i, j = heapq.heappop(h)
        if (i, j) == (m - 1, n - 1):
            return d
        if (i, j) in chot:
            continue
        chot.add((i, j))
        for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= x < m and 0 <= y < n and (x, y) not in chot:
                heapq.heappush(h, (max(d, abs(cao[x][y] - cao[i][j])), x, y))
