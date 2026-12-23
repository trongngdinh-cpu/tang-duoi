def xay(phan, C, chua):
    con, cap = C - chua, {}
    thu_tu = sorted(phan, key=lambda p: p["uu_tien"])
    for p in thu_tu:
        if p["it_nhat"] <= con:
            cap[p["ten"]] = p["it_nhat"]
            con -= p["it_nhat"]
        elif p["uu_tien"] == 0:
            raise ValueError(f"phần bắt buộc {p['ten']} không vừa ngân sách")
    for p in thu_tu:
        if p["ten"] in cap:
            them = min(con, p["token"] - cap[p["ten"]])
            cap[p["ten"]] += them
            con -= them
    return {p["ten"]: cap[p["ten"]] for p in phan if cap.get(p["ten"])}
