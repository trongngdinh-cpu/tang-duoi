from bisect import bisect_left
from collections import defaultdict
from itertools import accumulate

def lich_su(gd, ngay):
    theo = defaultdict(list)
    for k, d, tien in gd:
        theo[k].append((d, tien))
    so = {}
    for k, ds in theo.items():
        ds.sort()
        so[k] = ([d for d, _ in ds], [0, *accumulate(t for _, t in ds)])  #: Tổng cộng dồn: tổng của một đoạn chỉ là hiệu hai số.
    ra = []
    for k, d, _ in gd:
        moc, cong = so[k]
        i, j = bisect_left(moc, d - ngay), bisect_left(moc, d)  #: `bisect_left(moc, d)` lấy các giao dịch **trước** ngày này, không tính chính nó. Tính cả nó là dùng thông tin chưa có.
        ra.append((j - i, cong[j] - cong[i]))
    return ra
