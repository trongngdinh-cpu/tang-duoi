import hashlib

def bat(co, ten, khach, dang=()):
    l = co.get(ten)
    if l is None or l.get("bat") is not True or ten in dang or khach in l.get("cam", ()):  #: Cờ không tồn tại hoặc khai báo sai thì coi như tắt.
        return False
    if not all(bat(co, c, khach, (*dang, ten)) for c in l.get("can", ())):  #: Tính năng này cần tính năng khác thì cái kia cũng phải bật cho chính khách này.
        return False
    if khach in l.get("cho", ()):
        return True
    h = int.from_bytes(hashlib.sha256(f"{ten}:{khach}".encode()).digest()[:4], "big")  #: Băm để một khách luôn thấy cùng một kết quả.
    return h % 10000 < l.get("phan_tram", 100) * 100
