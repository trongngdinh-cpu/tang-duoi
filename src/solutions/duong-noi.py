from collections import deque

def noi(canh, a, b):
    duong, cho = {a: a}, deque([a])
    while cho:
        u = cho.popleft()
        if u == b:
            return duong[u]
        for x, q, y in canh:
            for v, mui in ((y, f" -{q}-> ") if x == u else (None, ""), (x, f" <-{q}- ") if y == u else (None, "")):  #: Đi được theo cả hai chiều của quan hệ, chỉ vẽ mũi tên khác nhau.
                if v is not None and v not in duong:
                    duong[v] = duong[u] + mui + v  #: Ghi luôn đường đi tới nút này. BFS nên đường tìm được là ngắn nhất.
                    cho.append(v)
    return None
