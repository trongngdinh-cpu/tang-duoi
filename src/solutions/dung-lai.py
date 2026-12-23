def trang_thai(su_kien, toi=None):
    tt, doi = {}, {"bat_dau": "dang", "xong": "xong", "huy": "huy"}
    for e in su_kien:
        if toi is not None and e["luc"] > toi:
            break
        if e["loai"] == "moc":
            tt = dict(e["trang_thai"])
        elif e["loai"] == "them":
            tt.setdefault(e["viec"], "cho")
        elif tt.get(e["viec"]) in ("cho", "dang"):
            tt[e["viec"]] = doi[e["loai"]]
    return tt
