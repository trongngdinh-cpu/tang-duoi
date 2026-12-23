def chuyen(agent, dau, tin, toi_da=3):
    lich_su, dang = [], dau
    while True:
        kq = agent[dang](tin, list(lich_su))
        if kq[0] == "tra_loi":
            return {"boi": dang, "tra_loi": kq[1], "lich_su": lich_su}
        _, toi, ly_do = kq
        lap = any((a, b) == (dang, toi) for a, b, _ in lich_su)
        lich_su.append((dang, toi, ly_do))
        if lap or toi not in agent or toi == dang or len(lich_su) > toi_da:
            return {"boi": "nguoi", "tra_loi": None, "lich_su": lich_su}
        dang = toi
