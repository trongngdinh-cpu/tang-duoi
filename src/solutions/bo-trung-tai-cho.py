def bo_trung(ds):
    ghi = 0
    for x in ds:
        if ghi == 0 or x != ds[ghi - 1]:  #: So với số **vừa ghi**, không so với số đứng trước trong dãy cũ. Dãy đã xếp nên số trùng luôn nằm cạnh nhau.
            ds[ghi] = x
            ghi += 1
    return ghi  #: Trả về số phần tử giữ lại. Phần nằm sau vị trí đó là đồ cũ, không quan tâm.
