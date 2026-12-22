from collections import deque

def dem_dao(luoi):
    gap, dem = set(), 0
    for i in range(len(luoi)):
        for j in range(len(luoi[0])):
            if luoi[i][j] == "0" or (i, j) in gap:
                continue
            dem += 1
            gap.add((i, j))
            q = deque([(i, j)])
            while q:
                a, b = q.popleft()
                for x, y in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                    if 0 <= x < len(luoi) and 0 <= y < len(luoi[0]) and luoi[x][y] == "1" and (x, y) not in gap:
                        gap.add((x, y))
                        q.append((x, y))
    return dem
