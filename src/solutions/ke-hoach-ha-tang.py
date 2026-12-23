import heapq

KHONG = object()

def _topo(ten, can):
    """Thứ được cần đứng trước, nhiều lựa chọn thì tên nhỏ trước."""
    con = {t: {c for c in can(t) if c in ten} for t in ten}
    h, ra = [t for t in ten if not con[t]], []
    heapq.heapify(h)
    while h:
        t = heapq.heappop(h)
        ra.append(t)
        for k in ten:
            if t in con[k]:
                con[k].remove(t)
                if not con[k]:
                    heapq.heappush(h, k)
    if len(ra) < len(ten):
        raise ValueError("phụ thuộc vòng tròn")
    return ra


def ke_hoach(muon, co, luat):
    for t, x in muon.items():
        for c in x["can"]:
            if c not in muon:
                raise ValueError(f"{t} cần {c} mà không có")
    lam_lai, sau, xoa = set(), [], {t for t in co if t not in muon}
    for t in _topo(set(muon), lambda t: muon[t]["can"]):
        m, c = muon[t], co.get(t)
        if c is None:
            sau.append(("tao", t))
            continue
        a, b = m["cau_hinh"], c["cau_hinh"]
        khoa = luat.get(c["loai"], {}).get("lam_lai", [])
        if m["loai"] != c["loai"] or any(a.get(k, KHONG) != b.get(k, KHONG) for k in khoa) or any(x in lam_lai for x in m["can"]):
            lam_lai.add(t)
            xoa.add(t)
            sau.append(("tao", t))
        elif a != b or set(m["can"]) != set(c["can"]):
            sau.append(("sua", t))
    can_boi = {t: [k for k in xoa if t in co[k]["can"]] for t in xoa}
    truoc = [("xoa", t) for t in _topo(xoa, can_boi.get)]
    return {"buoc": truoc + sau, "nguy": sorted(t for t in xoa if luat.get(co[t]["loai"], {}).get("du_lieu"))}
