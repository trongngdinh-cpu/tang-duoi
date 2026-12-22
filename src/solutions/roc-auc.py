from itertools import groupby

def auc(diem, y):
    co = sum(y)
    khong = len(y) - co
    if not co or not khong:
        raise ValueError("cần có cả hai lớp")
    thang = duoi = 0
    for _, nhom in groupby(sorted(zip(diem, y)), key=lambda c: c[0]):
        nhan = [l for _, l in nhom]
        a, b = sum(nhan), len(nhan) - sum(nhan)
        thang += a * duoi + 0.5 * a * b
        duoi += b
    return thang / (co * khong)
