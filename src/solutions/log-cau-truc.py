import contextvars
import json
from contextlib import contextmanager

CAM = ("mat_khau", "khoa_api", "token")

def che(k, v):
    if isinstance(v, dict):
        return {a: che(a, b) for a, b in v.items()}
    if isinstance(v, str) and any(c in str(k).lower() for c in CAM):
        return "***"
    return v


class Log:
    def __init__(self, ghi, dong_ho):
        self.ghi, self.dong_ho = ghi, dong_ho
        self.nc = contextvars.ContextVar("ngu_canh", default={})

    def __call__(self, su_kien, **them):
        d = {"luc": self.dong_ho(), "su_kien": su_kien, **self.nc.get(), **them}
        self.ghi(json.dumps({k: che(k, v) for k, v in d.items()}, ensure_ascii=False, default=str))

    @contextmanager
    def voi(self, **them):
        t = self.nc.set({**self.nc.get(), **them})
        try:
            yield
        finally:
            self.nc.reset(t)
