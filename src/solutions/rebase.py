def rebase(cha, thay_doi, goc_file, nhanh, dich):
    def duong(c):
        ra = []
        while c is not None:
            ra.append(c)
            c = cha[c]
        return ra[::-1]

    tren_dich = duong(dich)  #: Mọi commit đã có sẵn ở nhánh đích.
    file = dict(goc_file)
    for c in tren_dich:
        file.update(thay_doi[c])  #: Dựng lại nội dung file ở đầu nhánh đích.
    moi = []
    for c in duong(nhanh):
        if c in tren_dich:  #: Commit chung thì bỏ qua, chỉ chép phần riêng của nhánh mình.
            continue
        sau = {**file, **thay_doi[c]}
        if sau != file:  #: Chép sang mà không đổi gì thì bỏ, vì nội dung đó đã có ở đích rồi.
            moi.append(c + "'")  #: Dấu phẩy trên cho thấy đây là commit **mới**: cùng thay đổi nhưng khác cha nên khác mã.
            file = sau
    return moi, file
