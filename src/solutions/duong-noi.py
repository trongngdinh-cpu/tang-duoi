from collections import deque

def noi(canh, a, b):
    duong, cho = {a: a}, deque([a])
    while cho:
        u = cho.popleft()
        if u == b:
            return duong[u]
        for x, q, y in canh:
            for v, mui in ((y, f" -{q}-> ") if x == u else (None, ""), (x, f" <-{q}- ") if y == u else (None, "")):
                if v is not None and v not in duong:
                    duong[v] = duong[u] + mui + v
                    cho.append(v)
    return None
