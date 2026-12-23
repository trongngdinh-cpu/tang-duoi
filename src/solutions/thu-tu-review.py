def xep_review(pr, toi):
    con = [p for p in pr if p["tac_gia"] != toi and p["ci"] and toi not in p["duyet"] and len(p["duyet"]) < 2]  #: Bỏ các pull request không tới lượt mình: của chính mình, CI đỏ, đã duyệt rồi, hoặc đã đủ hai người duyệt.
    return [p["so"] for p in sorted(con, key=lambda p: (p["dong"] >= 200, p["gio"]))]  #: Cái nhỏ dưới 200 dòng lên trước, vì xem nhanh và gỡ kẹt cho người khác. Trong mỗi nhóm thì ai chờ lâu hơn đi trước.
