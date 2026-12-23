from collections import deque

def dem_dao(luoi):
    gap, dem = set(), 0
    for i in range(len(luoi)):
        for j in range(len(luoi[0])):
            if luoi[i][j] == "0" or (i, j) in gap:  #: Nước, hoặc đất đã thuộc một đảo đếm rồi.
                continue
            dem += 1  #: Gặp một mảnh đất mới thì chắc chắn là một đảo mới.
            gap.add((i, j))
            q = deque([(i, j)])
            while q:
                a, b = q.popleft()
                for x, y in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                    if 0 <= x < len(luoi) and 0 <= y < len(luoi[0]) and luoi[x][y] == "1" and (x, y) not in gap:
                        gap.add((x, y))  #: Đánh dấu lúc **thêm** vào hàng, không đợi lúc lấy ra. Đợi thì một ô bị thêm nhiều lần.
                        q.append((x, y))
    return dem
