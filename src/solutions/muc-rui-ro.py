def quyet(viec, luat, lich_su):
    bac = {"tu_lam": 0, "hoi": 1, "cam": 2}

    def khop(l):
        try:
            return bool(l["khi"](viec))
        except Exception:
            return l["muc"] != "tu_lam"  #: Luật bị lỗi khi kiểm: luật cấm và luật hỏi vẫn áp dụng, luật cho phép thì không.

    trung = [l for l in luat if khop(l)]
    muc = max((l["muc"] for l in trung), key=bac.get, default="hoi")  #: Nhiều luật cùng khớp thì lấy luật **chặt nhất**. Không luật nào khớp thì hỏi.
    hoi = [l for l in trung if l["muc"] == "hoi"]
    if muc == "hoi" and hoi and all("tin_sau" in l for l in hoi):
        lien = 0
        for ten, dong_y in reversed(lich_su):  #: Đếm số lần đồng ý liên tiếp gần nhất, chỉ một lần từ chối là đếm lại từ đầu.
            if ten == viec["ten"]:
                if not dong_y:
                    break
                lien += 1
        if lien >= max(l["tin_sau"] for l in hoi):
            return "tu_lam"
    return muc
