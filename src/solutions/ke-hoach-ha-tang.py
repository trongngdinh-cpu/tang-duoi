import heapq

KHONG = object()

def _topo(ten, can):
    """Thứ được cần đứng trước, nhiều lựa chọn thì tên nhỏ trước."""
    con = {t: {c for c in can(t) if c in ten} for t in ten}  #: Topological sort bằng heap: mỗi thứ còn đang chờ những ai.
    h, ra = [t for t in ten if not con[t]], []
    heapq.heapify(h)
    while h:
        t = heapq.heappop(h)  #: Lấy thứ không còn chờ ai, tên nhỏ trước để kết quả luôn ổn định.
        ra.append(t)
        for k in ten:
            if t in con[k]:
                con[k].remove(t)
                if not con[k]:
                    heapq.heappush(h, k)
    if len(ra) < len(ten):  #: Còn sót lại nghĩa là chúng chờ nhau thành vòng.
        raise ValueError("phụ thuộc vòng tròn")
    return ra


def ke_hoach(muon, co, luat):
    for t, x in muon.items():
        for c in x["can"]:
            if c not in muon:  #: Cần một thứ không hề được khai báo.
                raise ValueError(f"{t} cần {c} mà không có")
    lam_lai, sau, xoa = set(), [], {t for t in co if t not in muon}  #: Những thứ phải phá đi dựng lại, các bước tạo và sửa, và những thứ phải xóa.
    for t in _topo(set(muon), lambda t: muon[t]["can"]):
        m, c = muon[t], co.get(t)
        if c is None:  #: Muốn có mà chưa có: tạo.
            sau.append(("tao", t))
            continue
        a, b = m["cau_hinh"], c["cau_hinh"]
        khoa = luat.get(c["loai"], {}).get("lam_lai", [])
        if m["loai"] != c["loai"] or any(a.get(k, KHONG) != b.get(k, KHONG) for k in khoa) or any(x in lam_lai for x in m["can"]):  #: Đổi loại, đổi một thuộc tính không sửa tại chỗ được, hoặc thứ nó dựa vào phải làm lại: phá đi dựng lại.
            lam_lai.add(t)
            xoa.add(t)
            sau.append(("tao", t))
        elif a != b or set(m["can"]) != set(c["can"]):  #: Đổi thứ sửa được tại chỗ.
            sau.append(("sua", t))
    can_boi = {t: [k for k in xoa if t in co[k]["can"]] for t in xoa}
    truoc = [("xoa", t) for t in _topo(xoa, can_boi.get)]  #: Xóa theo thứ tự **ngược**: thứ dựa vào người khác bị xóa trước.
    return {"buoc": truoc + sau, "nguy": sorted(t for t in xoa if luat.get(co[t]["loai"], {}).get("du_lieu"))}  #: Kèm danh sách nguy hiểm: những thứ chứa dữ liệu mà sắp bị xóa.
