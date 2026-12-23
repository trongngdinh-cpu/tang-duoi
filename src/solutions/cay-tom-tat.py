def dung(doan, nhung, tom, nhom=3, toi_da_tang=5):
    nut = []

    def them(ds, tang):
        dau = len(nut)
        for (chu, con), v in zip(ds, nhung([c for c, _ in ds])):
            nut.append({"id": len(nut), "tang": tang, "chu": chu, "con": con, "v": v})
        return list(range(dau, len(nut)))

    if not doan:
        return []
    tang, so = them([(d, []) for d in doan], 0), 0
    while len(tang) > 1 and so < toi_da_tang:
        so, con_lai, moi = so + 1, list(tang), []
        while con_lai:
            g = con_lai.pop(0)
            gan = sorted(con_lai, key=lambda i: (-sum(a * b for a, b in zip(nut[g]["v"], nut[i]["v"])), i))[:nhom - 1]  #: Gom các đoạn giống nhau nhất, không nhất thiết phải đứng cạnh nhau.
            con_lai = [i for i in con_lai if i not in gan]
            con = sorted([g] + gan)
            moi.append((tom([nut[i]["chu"] for i in con]), con))  #: Tóm tắt cả nhóm thành một nút mới, rồi lại gom các nút mới. Tầng càng cao thì càng khái quát.
        tang = them(moi, so)
    return nut


def tim(nut, q, k):
    cha = {c: x["id"] for x in nut for c in x["con"]}

    def to_tien(i):
        ra = set()
        while i in cha:
            i = cha[i]
            ra.add(i)
        return ra

    diem = {x["id"]: sum(a * b for a, b in zip(x["v"], q)) for x in nut}
    chon = []
    for i in sorted(diem, key=lambda i: (-diem[i], i)):
        if len(chon) == k:
            break
        if not any(i in to_tien(j) or j in to_tien(i) for j in chon):  #: Đã lấy bản tóm tắt thì không lấy thêm các đoạn bên dưới nó.
            chon.append(i)
    return chon
