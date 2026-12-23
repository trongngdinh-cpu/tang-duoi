def xep(lich_su, bo, on_dinh=5):
    moi, doi = dict(bo), []
    for i in sorted({*bo, *(k for l in lich_su for k in l)}):
        ds = [l[i] for l in lich_su if i in l]
        if i not in bo:
            moi[i] = "nang luc"
            doi.append((i, "mới"))
        elif bo[i] == "nang luc" and len(ds) >= on_dinh and all(ds[-on_dinh:]):  #: Đạt đủ nhiều lần liên tiếp thì chuyển sang bộ chặn: từ nay mà đỏ là có chuyện.
            moi[i] = "hoi quy"
            doi.append((i, "lên hồi quy"))
        elif bo[i] == "hoi quy" and ds:
            gan = ds[-2 * on_dinh:]
            if sum(a != b for a, b in zip(gan, gan[1:])) >= 2:  #: Đổi qua đổi lại thì cho ra riêng, để nó không chặn oan.
                moi[i] = "chap chon"
                doi.append((i, "chập chờn"))
            elif not ds[-1]:
                doi.append((i, "tụt"))  #: Vốn xanh đều mà nay đỏ, đó mới là tụt thật.
    return moi, doi
