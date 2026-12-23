import hashlib

def bat(co, ten, khach, dang=()):
    l = co.get(ten)
    if l is None or l.get("bat") is not True or ten in dang or khach in l.get("cam", ()):
        return False
    if not all(bat(co, c, khach, (*dang, ten)) for c in l.get("can", ())):
        return False
    if khach in l.get("cho", ()):
        return True
    h = int.from_bytes(hashlib.sha256(f"{ten}:{khach}".encode()).digest()[:4], "big")
    return h % 10000 < l.get("phan_tram", 100) * 100
