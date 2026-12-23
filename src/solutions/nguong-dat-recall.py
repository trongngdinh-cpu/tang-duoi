from itertools import groupby

def chon(diem, y, recall):
    co = sum(y)
    if not co:
        return None
    tp = bao = 0
    tot = None
    for t, nhom in groupby(sorted(zip(diem, y), reverse=True), key=lambda c: c[0]):  #: Hạ ngưỡng dần, thêm từng nhóm có cùng điểm.
        nhan = [l for _, l in nhom]
        tp, bao = tp + sum(nhan), bao + len(nhan)
        if tp / co >= recall and (tot is None or tp / bao > tot[1]):  #: Đủ recall rồi mới so precision. Đặt điều kiện bắt buộc trước, rồi mới tối ưu thứ còn lại.
            tot = (t, tp / bao, tp / co)
    return tot
