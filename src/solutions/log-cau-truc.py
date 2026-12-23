import contextvars
import json
from contextlib import contextmanager

CAM = ("mat_khau", "khoa_api", "token")

def che(k, v):
    if isinstance(v, dict):
        return {a: che(a, b) for a, b in v.items()}
    if isinstance(v, str) and any(c in str(k).lower() for c in CAM):  #: Che theo tên trường, nên lập trình viên quên thì bí mật vẫn không vào log.
        return "***"
    return v


class Log:
    def __init__(self, ghi, dong_ho):
        self.ghi, self.dong_ho = ghi, dong_ho
        self.nc = contextvars.ContextVar("ngu_canh", default={})

    def __call__(self, su_kien, **them):
        d = {"luc": self.dong_ho(), "su_kien": su_kien, **self.nc.get(), **them}
        self.ghi(json.dumps({k: che(k, v) for k, v in d.items()}, ensure_ascii=False, default=str))  #: Mỗi dòng là một JSON, để máy lọc được theo từng trường.

    @contextmanager
    def voi(self, **them):
        t = self.nc.set({**self.nc.get(), **them})  #: Đặt một lần ở đầu yêu cầu, mọi dòng log bên trong tự có mã yêu cầu. `ContextVar` giữ riêng cho từng việc chạy cùng lúc.
        try:
            yield
        finally:
            self.nc.reset(t)
