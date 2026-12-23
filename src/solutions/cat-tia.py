def du_doan(cay, x):
    while "cot" in cay:
        cay = cay["trai"] if x[cay["cot"]] <= cay["nguong"] else cay["phai"]
    return cay["lop"]

def tia(cay, X, y):
    if "cot" not in cay:
        return dict(cay)
    trai = [(x, c) for x, c in zip(X, y) if x[cay["cot"]] <= cay["nguong"]]
    phai = [(x, c) for x, c in zip(X, y) if x[cay["cot"]] > cay["nguong"]]
    moi = {**cay, "trai": tia(cay["trai"], [x for x, _ in trai], [c for _, c in trai]),  #: Tỉa từ dưới lên: hai nhánh con tỉa xong mới xét tới nút này.
           "phai": tia(cay["phai"], [x for x, _ in phai], [c for _, c in phai])}
    if sum(c == cay["lop"] for c in y) >= sum(du_doan(moi, x) == c for x, c in zip(X, y)):  #: Thay cả cây con bằng một lá mà không kém đi trên tập val thì thay. Bằng điểm cũng tỉa, vì cây gọn hơn ít học vẹt hơn.
        return {"lop": cay["lop"]}
    return moi
