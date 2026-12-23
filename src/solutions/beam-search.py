from math import log

def beam(tiep, mo_dau, rong, dai, het):
    n = len(mo_dau)
    ds = [(0.0, tuple(mo_dau))]
    xong = lambda c: len(c) > n and c[-1] == het
    for _ in range(dai):
        if all(xong(c) for _, c in ds):
            break
        moi = [x for x in ds if xong(x[1])]
        for d, c in ds:
            if not xong(c):
                moi += [(d + log(q), (*c, t)) for t, q in tiep(c).items() if q > 0]  #: Cộng log xác suất thay cho nhân.
        ds = sorted(moi, key=lambda x: (-x[0], x[1]))[:rong]  #: Chỉ giữ `rong` câu tốt nhất ở mỗi bước.
    return min(ds, key=lambda x: (-x[0] / max(1, len(x[1]) - n), x[1]))[1]  #: Chia cho độ dài, nếu không câu ngắn luôn thắng vì cộng ít số âm hơn.
