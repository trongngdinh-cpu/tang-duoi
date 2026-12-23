def phan_loai(lich_su, toi_thieu=10):
    chay = {}
    for c, kq in lich_su:
        for t, k in kq.items():
            chay.setdefault(t, []).append((c, k))
    ra = {}
    for t in sorted(chay):
        ds, tu = chay[t], None
        kq = [k for _, k in ds]
        hai = len(set(ds)) > len({c for c, _ in ds})  #: Cùng một commit mà lúc xanh lúc đỏ thì chắc chắn là chập chờn, vì code không đổi.
        doi = sum(a != b for a, b in zip(kq, kq[1:]))
        if hai or (len(ds) >= toi_thieu and doi >= 4 and doi / (len(ds) - 1) >= 0.3):  #: Hoặc đổi qua đổi lại quá nhiều lần.
            loai = "chap chon"
        elif len(ds) < toi_thieu:
            loai = "it du lieu"
        elif not kq[-1]:
            loai, i = "hong", len(ds) - 1
            while i > 0 and not kq[i - 1]:  #: Đỏ liên tục thì lùi về tìm commit đầu tiên bị đỏ.
                i -= 1
            tu = ds[i][0]
        else:
            loai = "tot"
        ra[t] = {"loai": loai, "do": round(1 - sum(kq) / len(kq), 3), "tu": tu}
    return ra
