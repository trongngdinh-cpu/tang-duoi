def chen(ds, moi):
    trai = [k for k in ds if k[1] < moi[0]]  #: Các khoảng kết thúc trước khi khoảng mới bắt đầu thì giữ nguyên.
    phai = [k for k in ds if k[0] > moi[1]]
    cham = ds[len(trai):len(ds) - len(phai)]  #: Phần ở giữa là các khoảng bị đụng, gộp hết vào khoảng mới.
    if cham:
        moi = [min(moi[0], cham[0][0]), max(moi[1], cham[-1][1])]
    return trai + [moi] + phai
