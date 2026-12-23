def chuan_bi(ds, loai, mo_hinh, dem):
    if loai not in ("hoi", "doan"):
        raise ValueError(f"loại phải là hoi hoặc doan, không phải {loai!r}")
    dau = mo_hinh.get("tien_to", {}).get(loai, "")
    ra = [dau + s for s in ds]
    return ra, [i for i, s in enumerate(ra) if dem(s) > mo_hinh["toi_da"]]
