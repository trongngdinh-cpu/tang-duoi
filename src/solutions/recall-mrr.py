def do(kq, dung, k):
    tong = [0.0, 0.0, 0.0]
    for q, can in dung.items():
        dau = list(dict.fromkeys(kq.get(q, [])[:k]))
        vi_tri = [i for i, x in enumerate(dau, 1) if x in can]
        tong[0] += len(vi_tri) / len(can)
        tong[1] += len(vi_tri) / k
        tong[2] += 1 / vi_tri[0] if vi_tri else 0
    return {ten: round(t / len(dung), 3) for ten, t in zip(("recall", "precision", "mrr"), tong)}
