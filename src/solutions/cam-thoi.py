from collections import deque

def lan(luoi):
    a = [r[:] for r in luoi]
    q = deque((i, j, 0) for i, r in enumerate(a) for j, v in enumerate(r) if v == 2)
    tuoi, phut = sum(v == 1 for r in a for v in r), 0
    while q:
        i, j, phut = q.popleft()
        for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= x < len(a) and 0 <= y < len(a[0]) and a[x][y] == 1:
                a[x][y] = 2
                tuoi -= 1
                q.append((x, y, phut + 1))
    return -1 if tuoi else phut
