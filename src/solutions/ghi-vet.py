from contextlib import contextmanager
from contextvars import ContextVar

class _Span:
    def __init__(self, tt):
        self.tt = tt

    def them(self, **kw):
        self.tt.update(kw)


class Vet:
    def __init__(self, dong_ho):
        self.dong_ho, self.xong, self.n, self.dang = dong_ho, [], 0, ContextVar("dang", default=None)

    @contextmanager
    def span(self, ten, **thuoc_tinh):
        self.n += 1
        id, cha, s, loi = self.n, self.dang.get(), _Span(thuoc_tinh), None
        the = self.dang.set(id)
        dau = self.dong_ho()
        try:
            yield s
        except BaseException as e:
            loi = f"{type(e).__name__}: {e}"
            raise
        finally:
            self.dang.reset(the)
            self.xong.append({"id": id, "cha": cha, "ten": ten, "dau": dau, "cuoi": self.dong_ho(), "loi": loi, "tt": s.tt})
