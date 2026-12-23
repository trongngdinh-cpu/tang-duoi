from fnmatch import fnmatchcase

def _hop(luat, vai, nguoi, viec, loai):
    co, xet = set(), list(nguoi.get("vai", []))
    while xet:
        v = xet.pop()
        if v not in co:
            co.add(v)
            xet += vai.get(v, [])  #: Vai này bao gồm vai kia thì đi theo cho hết, `co` giữ cho không đi vòng mãi.
    return [(i, l) for i, l in enumerate(luat) if l["vai"] in co and l["loai"] in ("*", loai) and fnmatchcase(viec, l["viec"])]


THIEU = object()

def _gia_tri(g, nguoi):
    """Trả về (giá trị, có phải list không); THIEU nếu người dùng không có trường đó."""
    if isinstance(g, str) and g.startswith("$"):
        g = nguoi.get(g[1:], THIEU)
        return g, isinstance(g, list)
    return g, False


def duoc(luat, vai, nguoi, viec, vat):
    cho = None
    for i, l in _hop(luat, vai, nguoi, viec, vat["loai"]):
        thoa = True
        for t, g in l.get("khi", {}).items():
            g, ds = _gia_tri(g, nguoi)
            if t not in vat or g is THIEU or (vat[t] not in g if ds else vat[t] != g):  #: Điều kiện như "tài liệu của chính mình": so trường của tài liệu với thông tin của người dùng. Thiếu thông tin thì coi như không khớp.
                thoa = False
                break
        if thoa and not l["cho"]:  #: Một luật cấm khớp là cấm luôn, dù có bao nhiêu luật cho phép.
            return False, i
        if thoa and cho is None:
            cho = i
    return cho is not None, cho  #: Không luật nào nói gì thì mặc định là **không**.


def loc(luat, vai, nguoi, viec, loai):
    phan = {True: [], False: []}
    for _, l in _hop(luat, vai, nguoi, viec, loai):
        dk, ts = [], []
        for t, g in l.get("khi", {}).items():
            g, ds = _gia_tri(g, nguoi)
            if g is THIEU or (ds and not g):
                dk, ts = ["1 = 0"], []
                break
            dk.append(f"{t} IN ({', '.join('?' * len(g))})" if ds else f"{t} = ?")
            ts += g if ds else [g]
        phan[l["cho"]].append((f"({' AND '.join(dk) or '1 = 1'})", ts))
    if not phan[True]:
        return "1 = 0", []
    sql = "(" + " OR ".join(d for d, _ in phan[True]) + ")" + "".join(f" AND NOT COALESCE({d}, 0)" for d, _ in phan[False])  #: Đổi cùng bộ luật thành điều kiện SQL, để database chỉ trả về đúng những dòng được xem.
    return sql, [x for k in (True, False) for _, ts in phan[k] for x in ts]
