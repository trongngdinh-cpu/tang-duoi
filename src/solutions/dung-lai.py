def trang_thai(su_kien, toi=None):
    tt, doi = {}, {"bat_dau": "dang", "xong": "xong", "huy": "huy"}
    for e in su_kien:
        if toi is not None and e["luc"] > toi:  #: Dừng ở một thời điểm bất kỳ: xem được trạng thái của quá khứ.
            break
        if e["loai"] == "moc":
            tt = dict(e["trang_thai"])  #: Gặp mốc thì lấy luôn, không cần đi lại từ đầu.
        elif e["loai"] == "them":
            tt.setdefault(e["viec"], "cho")
        elif tt.get(e["viec"]) in ("cho", "dang"):  #: Việc đã xong hoặc đã hủy thì sự kiện tới muộn không đổi được nữa.
            tt[e["viec"]] = doi[e["loai"]]
    return tt
