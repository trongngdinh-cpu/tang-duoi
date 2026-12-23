import random

def chon(log, tang, n, it_nhat=5, nhan=None, hat=0):
    nhom, nhan = {}, nhan or {}
    for i, c in enumerate(log):
        nhom.setdefault(tang(c), []).append(i)  #: Gom số thứ tự các câu theo tầng.
    so = {t: min(it_nhat, len(ds)) for t, ds in nhom.items()}  #: Mỗi tầng được bảo đảm một mức tối thiểu, hoặc lấy hết nếu tầng quá nhỏ.
    if sum(so.values()) > n:
        raise ValueError(f"{n} câu không đủ cho {len(nhom)} tầng, mỗi tầng {it_nhat}")
    ten = sorted(nhom, key=str)
    while sum(so.values()) < n:  #: Phần còn lại phát từng suất một.
        con = [t for t in ten if so[t] < len(nhom[t])]
        if not con:
            break
        so[max(con, key=lambda t: len(nhom[t]) * nhan.get(t, 1) / (so[t] + 1))] += 1  #: Suất tiếp theo cho tầng đang bị thiệt nhất so với cỡ của nó. `nhan` để ưu tiên tầng quan trọng.
    ra = []
    for t, ds in nhom.items():
        if so[t]:
            w = len(ds) / len(log) / so[t]  #: Mỗi câu được chọn đại diện cho bao nhiêu phần của log thật. Tầng lấy dư thì mỗi câu nhẹ đi.
            ra += [(i, w) for i in random.Random(f"{hat}-{t}").sample(ds, so[t])]  #: Mỗi tầng một hạt giống riêng, nên thêm tầng mới không làm đổi câu đã chọn ở tầng cũ.
    return sorted(ra)


def diem(chon, dung):
    return round(sum(w * dung[i] for i, w in chon), 4)  #: Điểm chung có cân lại theo tỉ lệ thật.
