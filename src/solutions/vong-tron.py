import math
from datetime import datetime, timedelta

def tu_ngay_gio(s):
    d = datetime.fromisoformat(s)
    goc = 2 * math.pi * (d.hour + d.minute / 60) / 24  #: Đặt giờ lên một vòng tròn, để 23 giờ và 0 giờ nằm cạnh nhau.
    return {"gio_sin": math.sin(goc), "gio_cos": math.cos(goc), "thu": d.weekday(),  #: Cần cả sin và cos. Chỉ có một thì hai giờ khác nhau sẽ ra cùng một số.
            "cuoi_tuan": d.weekday() >= 5, "cuoi_thang": (d + timedelta(days=3)).month != d.month}
