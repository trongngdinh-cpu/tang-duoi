import math
from datetime import datetime, timedelta

def tu_ngay_gio(s):
    d = datetime.fromisoformat(s)
    goc = 2 * math.pi * (d.hour + d.minute / 60) / 24
    return {"gio_sin": math.sin(goc), "gio_cos": math.cos(goc), "thu": d.weekday(),
            "cuoi_tuan": d.weekday() >= 5, "cuoi_thang": (d + timedelta(days=3)).month != d.month}
