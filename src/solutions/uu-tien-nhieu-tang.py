from collections import deque

def nhieu_tang(viec, luot):
    tang = [deque() for _ in luot]
    tang[0].extend(viec)
    ra = []
    while any(tang):
        i = next(k for k, q in enumerate(tang) if q)
        ten, con = tang[i].popleft()
        t = min(luot[i], con)
        ra.append((ten, t))
        if con > t:
            tang[min(i + 1, len(tang) - 1)].append((ten, con - t))
    return ra
