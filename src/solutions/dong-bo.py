import hashlib

def dong_bo(nguon, kho, cat, nhung, max_xoa=0.2, ep=False):
    bam = lambda s: hashlib.sha256(s.encode()).hexdigest()
    xoa = [t for t in kho if t not in nguon]  #: Có trong kho mà nguồn không còn.
    if len(xoa) > max_xoa * len(kho) and not ep:  #: Xóa quá nhiều một lúc thường là do nguồn bị lỗi, không phải do người ta xóa thật. Dừng cho người xem.
        raise RuntimeError(f"sắp xóa {len(xoa)}/{len(kho)} tài liệu, dừng lại để người xem")
    dem = {"them": 0, "sua": 0, "xoa": len(xoa), "bo_qua": 0, "nhung": 0}
    ke, can = [], []
    for t, chu in nguon.items():
        b, cu = bam(chu), kho.get(t)
        if cu and cu["bam"] == b:  #: Tài liệu không đổi: bỏ qua, không tốn gì.
            dem["bo_qua"] += 1
            continue
        dem["sua" if cu else "them"] += 1
        doan = {bam(d): d for d in cat(chu)}  #: Cắt đoạn và băm từng đoạn.
        co = cu["doan"] if cu else {}
        ke.append((t, b, doan, co))
        can += [d for h, d in doan.items() if h not in co]  #: Chỉ gom những đoạn **chưa có** vector.
    vec = iter(nhung(can) if can else [])  #: Nhúng một lần cho tất cả. Hỏng ở đây thì kho vẫn còn nguyên, vì chưa ghi gì.
    dem["nhung"] = len(can)
    for t, b, doan, co in ke:
        kho[t] = {"bam": b, "doan": {h: co[h] if h in co else next(vec) for h in doan}}  #: Đoạn cũ thì dùng lại vector cũ, đoạn mới thì lấy vector kế tiếp.
    for t in xoa:  #: Xóa sau cùng.
        del kho[t]
    return dem
