def bao_cao(ca, giam_khao, nguong_kappa=0.6):
    ds, hong = [], 0
    for c in ca:
        try:
            ds.append((c, bool(giam_khao(c["bai"]))))
        except Exception:
            hong += 1
    tl = lambda x: round(sum(x) / len(x), 3) if x else None
    n, kappa = len(ds), None
    if n:
        po = sum(c["nguoi"] == m for c, m in ds) / n
        x, y = sum(c["nguoi"] for c, _ in ds), sum(m for _, m in ds)
        pe = (x * y + (n - x) * (n - y)) / n ** 2
        kappa = 1.0 if pe == 1 else round((po - pe) / (1 - pe), 3)
    nhom = {}
    for c, m in ds:
        nhom.setdefault(c["nhom"], []).append(c["nguoi"] == m)
    du = sorted(t for t, v in nhom.items() if len(v) >= 5)
    lot = [(c["bai"], "bỏ lọt") for c, m in ds if m and not c["nguoi"]]
    oan = [(c["bai"], "oan") for c, m in ds if c["nguoi"] and not m]
    return {"kappa": kappa, "bat_hong": tl([not m for c, m in ds if not c["nguoi"]]), "oan": tl([not m for c, m in ds if c["nguoi"]]),
            "hong": hong, "te_nhat": min(du, key=lambda t: sum(nhom[t]) / len(nhom[t])) if du else None, "lech": (lot + oan)[:5],
            "dung_duoc": kappa is not None and kappa >= nguong_kappa and hong <= 0.02 * len(ca)}
