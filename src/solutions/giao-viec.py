from itertools import combinations

def soat(ds):
    loi = [f"{v['ten']}: thiếu {t}" for v in ds for t in ("muc_tieu", "ranh_gioi", "cong_cu", "dang_ra") if not v.get(t)]
    tu = lambda v: set((v.get("muc_tieu") or "").lower().split())
    for a, b in combinations(ds, 2):
        x, y = tu(a), tu(b)
        if x and y and len(x & y) / len(x | y) >= 0.6:
            loi.append(f"{a['ten']} và {b['ten']}: trùng việc")
    return loi
