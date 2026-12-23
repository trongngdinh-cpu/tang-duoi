def gop(chu, nghia, alpha=0.5):
    def chuan(d):
        if not d:
            return {}
        lo, hi = min(d.values()), max(d.values())
        return {i: (v - lo) / (hi - lo) if hi > lo else 1.0 for i, v in d.items()}  #: Hai máy chấm theo hai thang khác nhau, phải kéo về 0 tới 1 trước khi cộng.

    a, b = chuan(chu), chuan(nghia)
    ra = [(i, round(alpha * b.get(i, 0) + (1 - alpha) * a.get(i, 0), 4)) for i in a.keys() | b.keys()]  #: Không có mặt trong một danh sách thì bên đó tính 0 điểm.
    return sorted(ra, key=lambda x: (-x[1], x[0]))
