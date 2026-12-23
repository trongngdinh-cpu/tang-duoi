import hashlib

def dong_bo(nguon, kho, cat, nhung, max_xoa=0.2, ep=False):
    bam = lambda s: hashlib.sha256(s.encode()).hexdigest()
    xoa = [t for t in kho if t not in nguon]
    if len(xoa) > max_xoa * len(kho) and not ep:
        raise RuntimeError(f"sắp xóa {len(xoa)}/{len(kho)} tài liệu, dừng lại để người xem")
    dem = {"them": 0, "sua": 0, "xoa": len(xoa), "bo_qua": 0, "nhung": 0}
    ke, can = [], []
    for t, chu in nguon.items():
        b, cu = bam(chu), kho.get(t)
        if cu and cu["bam"] == b:
            dem["bo_qua"] += 1
            continue
        dem["sua" if cu else "them"] += 1
        doan = {bam(d): d for d in cat(chu)}
        co = cu["doan"] if cu else {}
        ke.append((t, b, doan, co))
        can += [d for h, d in doan.items() if h not in co]
    vec = iter(nhung(can) if can else [])
    dem["nhung"] = len(can)
    for t, b, doan, co in ke:
        kho[t] = {"bam": b, "doan": {h: co[h] if h in co else next(vec) for h in doan}}
    for t in xoa:
        del kho[t]
    return dem
