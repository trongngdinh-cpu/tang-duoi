from itertools import combinations

def soat(ds):
    loi = [f"{v['ten']}: thiếu {t}" for v in ds for t in ("muc_tieu", "ranh_gioi", "cong_cu", "dang_ra") if not v.get(t)]  #: Mỗi agent con không biết gì ngoài lời giao, nên thiếu một trong bốn mục là dễ làm sai.
    tu = lambda v: set((v.get("muc_tieu") or "").lower().split())
    for a, b in combinations(ds, 2):
        x, y = tu(a), tu(b)
        if x and y and len(x & y) / len(x | y) >= 0.6:  #: Hai lời giao giống nhau quá nhiều thì hai agent sẽ làm cùng một việc.
            loi.append(f"{a['ten']} và {b['ten']}: trùng việc")
    return loi
