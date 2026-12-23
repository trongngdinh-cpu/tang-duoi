def so_doi(hoi, a, b, giam_khao):
    def doc(chu):  #: Đọc dòng cuối cùng của câu trả lời. Không ra 1, 2 hay hòa thì coi như hỏng.
        dong = [d.strip() for d in chu.splitlines() if d.strip()]
        k = dong[-1].strip("*. ").lower() if dong else ""
        return k if k in ("1", "2", "hòa") else None

    dem = {"a": 0, "b": 0, "hoa": 0, "hong": 0}
    goi = vi_tri = 0
    for h, x, y in zip(hoi, a, b):
        if x == y:  #: Hai câu giống hệt nhau thì hòa luôn, khỏi tốn tiền hỏi.
            dem["hoa"] += 1
            continue
        r1, r2 = doc(giam_khao(h, x, y)), doc(giam_khao(h, y, x))  #: Hỏi **hai lần**, lần sau đổi chỗ hai câu.
        if r1 is None or r2 is None:
            dem["hong"] += 1
            continue
        goi += 1
        vi_tri += r1 == r2 != "hòa"  #: Cả hai lần đều chọn cùng một **vị trí**, tức là nó chọn chỗ ngồi chứ không chọn nội dung.
        dem["a" if (r1, r2) == ("1", "2") else "b" if (r1, r2) == ("2", "1") else "hoa"] += 1  #: A chỉ thắng khi thắng ở **cả hai** chỗ ngồi. Còn lại là hòa.
    tong = dem["a"] + dem["b"] + dem["hoa"]
    return dem | {"ti_le_a": round((dem["a"] + dem["hoa"] / 2) / tong, 3) if tong else None,
                  "thien_vi": round(vi_tri / goi, 3) if goi else 0.0}
