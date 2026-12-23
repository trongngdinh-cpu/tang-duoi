import calendar
import re
from datetime import date, timedelta

def loc(cau, hom_nay):
    n = hom_nay

    def thang(m, y):
        if not 1 <= m <= 12:
            return None
        return date(y, m, 1), date(y, m, calendar.monthrange(y, m)[1])

    nam = lambda y: (date(y, 1, 1), date(y, 12, 31))
    ngay = lambda k: (n - timedelta(k),) * 2
    hai = n - timedelta(n.weekday())
    tuan = lambda k: (hai - timedelta(7 * k), hai - timedelta(7 * k - 6))
    truoc = n.replace(day=1) - timedelta(1)
    T = r"tháng (\d{1,2})(?!\d)"
    luat = [(r"hôm nay", lambda m: ngay(0)), (r"hôm qua", lambda m: ngay(1)), (r"tuần này", lambda m: tuan(0)), (r"tuần trước", lambda m: tuan(1)),
            (r"tháng này", lambda m: thang(n.month, n.year)), (r"tháng trước", lambda m: thang(truoc.month, truoc.year)),
            (r"năm nay", lambda m: nam(n.year)), (r"năm ngoái", lambda m: nam(n.year - 1)), (r"năm (\d{4})(?!\d)", lambda m: nam(int(m[1]))),
            (T + r"(?: năm |/)(\d{4})(?!\d)", lambda m: thang(int(m[1]), int(m[2]))), (T + r" năm nay", lambda m: thang(int(m[1]), n.year)),
            (T + r" năm ngoái", lambda m: thang(int(m[1]), n.year - 1)), (T, lambda m: thang(int(m[1]), n.year if int(m[1]) <= n.month else n.year - 1))]
    hop = [(m.start(), -len(m[0]), m, kq) for mau, f in luat for m in re.finditer(mau, cau, re.I) if (kq := f(m))]
    if not hop:
        return " ".join(cau.split()), None
    _, _, m, kq = min(hop, key=lambda x: x[:2])
    return " ".join((cau[:m.start()] + " " + cau[m.end():]).split()), kq
