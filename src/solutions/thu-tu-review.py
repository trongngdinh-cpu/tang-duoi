def xep_review(pr, toi):
    con = [p for p in pr if p["tac_gia"] != toi and p["ci"] and toi not in p["duyet"] and len(p["duyet"]) < 2]
    return [p["so"] for p in sorted(con, key=lambda p: (p["dong"] >= 200, p["gio"]))]
