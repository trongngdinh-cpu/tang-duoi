from collections import Counter

def chan_doan(mau, tim, tra_loi, cham, k=5):
    dem = Counter()
    for m in mau:
        ids = tim(m["hoi"], k)
        if cham(tra_loi(m["hoi"], ids), m["dap"]):
            dem["dung"] += 1
            continue
        du = m["dung"] <= set(ids)
        chuan = cham(tra_loi(m["hoi"], sorted(m["dung"])), m["dap"])
        dem[{(False, True): "tim", (True, True): "nhieu", (True, False): "viet", (False, False): "ca hai"}[du, bool(chuan)]] += 1
    loi = max(("tim", "nhieu", "viet", "ca hai"), key=lambda l: dem[l])
    return dict(dem), loi if dem[loi] else None
