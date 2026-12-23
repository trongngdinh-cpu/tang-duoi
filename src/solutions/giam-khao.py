def so_doi(hoi, a, b, giam_khao):
    def doc(chu):
        dong = [d.strip() for d in chu.splitlines() if d.strip()]
        k = dong[-1].strip("*. ").lower() if dong else ""
        return k if k in ("1", "2", "hòa") else None

    dem = {"a": 0, "b": 0, "hoa": 0, "hong": 0}
    goi = vi_tri = 0
    for h, x, y in zip(hoi, a, b):
        if x == y:
            dem["hoa"] += 1
            continue
        r1, r2 = doc(giam_khao(h, x, y)), doc(giam_khao(h, y, x))
        if r1 is None or r2 is None:
            dem["hong"] += 1
            continue
        goi += 1
        vi_tri += r1 == r2 != "hòa"
        dem["a" if (r1, r2) == ("1", "2") else "b" if (r1, r2) == ("2", "1") else "hoa"] += 1
    tong = dem["a"] + dem["b"] + dem["hoa"]
    return dem | {"ti_le_a": round((dem["a"] + dem["hoa"] / 2) / tong, 3) if tong else None,
                  "thien_vi": round(vi_tri / goi, 3) if goi else 0.0}
