from collections import deque

def chia_luot(viec, luot, phi):
    q, gio, truoc, xong = deque(viec), 0, None, {}
    while q:
        ten, con = q.popleft()
        if truoc not in (None, ten):
            gio += phi
        t = min(luot, con)
        gio, truoc = gio + t, ten
        if con > t:
            q.append((ten, con - t))
        else:
            xong[ten] = gio
    return xong
