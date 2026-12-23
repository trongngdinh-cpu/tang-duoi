def rrf(ds, k=60, trong_so=None, top=None):
    trong_so = [1] * len(ds) if trong_so is None else trong_so
    if len(trong_so) != len(ds):  #: `zip` sẽ âm thầm bỏ bớt nếu hai list lệch nhau.
        raise ValueError("số trọng số phải bằng số danh sách")
    diem, tot = {}, {}
    for d, w in zip(ds, trong_so):
        for h, i in enumerate(dict.fromkeys(d), 1):  #: Hạng đếm từ 1. `dict.fromkeys` bỏ mục trùng trong cùng một danh sách.
            diem[i] = diem.get(i, 0) + w / (k + h)  #: Cộng phần góp của danh sách này.
            tot[i] = min(tot.get(i, h), h)  #: Nhớ hạng tốt nhất từng đạt, để phân xử khi hòa điểm.
    xep = sorted(diem, key=lambda i: (-round(diem[i], 6), tot[i]))  #: Điểm giảm dần. Làm tròn trước khi so để sai số float không quyết định thứ tự.
    return [(i, round(diem[i], 6)) for i in xep[:top]]
