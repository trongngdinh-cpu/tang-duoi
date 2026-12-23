def do(kq, dung, k):
    tong = [0.0, 0.0, 0.0]
    for q, can in dung.items():
        dau = list(dict.fromkeys(kq.get(q, [])[:k]))  #: Bỏ trùng, nếu không trả một tài liệu năm lần cũng được tính năm điểm.
        vi_tri = [i for i, x in enumerate(dau, 1) if x in can]
        tong[0] += len(vi_tri) / len(can)
        tong[1] += len(vi_tri) / k
        tong[2] += 1 / vi_tri[0] if vi_tri else 0  #: MRR chỉ nhìn kết quả đúng **đầu tiên**: đứng nhất được 1, đứng nhì được 0.5.
    return {ten: round(t / len(dung), 3) for ten, t in zip(("recall", "precision", "mrr"), tong)}
