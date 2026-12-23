def ke_hoach(bang, goc, khoa, giu=()):
    dong = {(b, d["id"]): d for b, x in bang.items() for d in x["dong"]}
    if (goc, khoa) not in dong:
        raise KeyError((goc, khoa))
    con = {}
    for (b, i), d in dong.items():
        for cot, (cha, cach) in bang[b]["tro"].items():
            if d.get(cot) is not None:
                con.setdefault((cha, d[cot]), []).append((b, i, cot, cach))  #: Lập bảng ngược: ai đang trỏ tới dòng này.
    xoa, an, xet = {(goc, khoa)}, {}, [(goc, khoa)]
    while xet:
        for b, i, cot, cach in con.get(xet.pop(), []):
            if cach == "xoa" and b not in giu:  #: Dữ liệu của riêng người đó thì xóa theo, và đi tiếp tới những gì trỏ vào nó.
                if (b, i) not in xoa:
                    xoa.add((b, i))
                    xet.append((b, i))
            else:
                an.setdefault((b, i), set()).add(cot)  #: Bảng bắt buộc phải giữ, như hóa đơn, thì chỉ xóa phần nhận ra được là ai.
    buoc = []
    for k, d in dong.items():
        if k in an and k not in xoa:
            cot = sorted(c for c in an[k] | set(bang[k[0]].get("rieng", [])) if d.get(c) is not None)
            if cot:
                buoc.append(("an-danh", *k, cot))
    con_lai = [k for k in dong if k in xoa]
    tro = {k: {c: (cha, dong[k][c]) for c, (cha, _) in bang[k[0]]["tro"].items() if dong[k].get(c) is not None} for k in con_lai}
    while con_lai:
        dich = {v for k in con_lai for v in tro[k].values() if v != k}
        k = next((k for k in con_lai if k not in dich), None)  #: Xóa con trước, cha sau, nếu không database sẽ từ chối.
        if k is None:
            k = con_lai[0]  #: Hai dòng trỏ vào nhau thì phải gỡ một dây ra trước.
            for j in con_lai:
                for c in [c for c, v in tro[j].items() if v == k and j != k]:
                    buoc.append(("go", *j, c))
                    del tro[j][c]
        buoc.append(("xoa", *k))
        con_lai.remove(k)
    return buoc
