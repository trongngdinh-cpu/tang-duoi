from itertools import groupby

def chon(diem, y, recall):
    co = sum(y)
    if not co:
        return None
    tp = bao = 0
    tot = None
    for t, nhom in groupby(sorted(zip(diem, y), reverse=True), key=lambda c: c[0]):
        nhan = [l for _, l in nhom]
        tp, bao = tp + sum(nhan), bao + len(nhan)
        if tp / co >= recall and (tot is None or tp / bao > tot[1]):
            tot = (t, tp / bao, tp / co)
    return tot
