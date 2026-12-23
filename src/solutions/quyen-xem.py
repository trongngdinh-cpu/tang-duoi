def tim(doan, nguoi, nhom_cua, k, cham):
    try:
        nhom = set(nhom_cua(nguoi) or ())
    except Exception:
        nhom = set()
    nhom |= {"*", "u:" + nguoi}
    duoc = [d for d in doan if nhom & d.get("cho", set()) and not nhom & d.get("cam", set())]
    diem = [cham(d) for d in duoc]
    xep = sorted(range(len(duoc)), key=lambda i: -diem[i])[:k]
    return [duoc[i]["id"] for i in xep], len(duoc)
