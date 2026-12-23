def kiem(ke_hoach, ham, max_viec=20):
    loi, ids, can, thay = [], {v["id"] for v in ke_hoach}, {}, set()
    if len(ke_hoach) > max_viec:
        loi.append(f"quá {len(ke_hoach)} việc, tối đa {max_viec}")
    for v in ke_hoach:
        i = v["id"]
        if i in thay:
            loi.append(f"trùng id {i}")
        thay.add(i)
        if v["ham"] not in ham:
            loi.append(f"{i}: không có hàm {v['ham']}")
        else:
            loi += [f"{i}: thiếu tham số {p}" for p in sorted(ham[v["ham"]] - set(v["doi_so"]))]  #: Soát trước khi chạy: thiếu tham số thì phát hiện ngay, không đợi tới giữa chừng.
        for x in v["doi_so"].values():
            if isinstance(x, str) and x.startswith("$"):
                if x[1:] in ids:
                    can.setdefault(i, []).append(x[1:])  #: `$a` nghĩa là "lấy kết quả của việc a", nên việc này phải chờ việc a.
                else:
                    loi.append(f"{i}: tham chiếu {x} không tồn tại")
    xong, duong = set(), []

    def di(u):
        if u in duong:  #: Gặp lại một việc còn đang đi dở thì đó là vòng tròn.
            return duong[duong.index(u):] + [u]
        if u in xong:
            return None
        duong.append(u)
        for w in can.get(u, []):
            if vong := di(w):
                return vong
        duong.pop()
        xong.add(u)
        return None

    for u in can:
        if vong := di(u):
            return loi + ["vòng tròn: " + " → ".join(vong)]
    return loi
