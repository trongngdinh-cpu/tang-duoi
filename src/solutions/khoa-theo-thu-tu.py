def chuyen(tk, khoa, a, b, tien):
    if a == b:
        return False
    with khoa[min(a, b)], khoa[max(a, b)]:
        if tk[a] < tien:
            return False
        tk[a] -= tien
        tk[b] += tien
        return True
