from contextlib import contextmanager
from contextvars import ContextVar

class _Span:
    def __init__(self, tt):
        self.tt = tt

    def them(self, **kw):  #: Cho phép ghi thêm thông tin khi span đang chạy, ví dụ số token.
        self.tt.update(kw)


class Vet:
    def __init__(self, dong_ho):
        self.dong_ho, self.xong, self.n, self.dang = dong_ho, [], 0, ContextVar("dang", default=None)  #: `ContextVar` nhớ span đang mở. Khác biến thường ở chỗ mỗi task của asyncio có bản riêng, nên chạy song song không lẫn cha con.

    @contextmanager
    def span(self, ten, **thuoc_tinh):
        self.n += 1
        id, cha, s, loi = self.n, self.dang.get(), _Span(thuoc_tinh), None  #: Cha là span đang mở lúc này.
        the = self.dang.set(id)  #: Từ giờ mình là span đang mở.
        dau = self.dong_ho()
        try:
            yield s  #: Chạy phần code nằm trong khối `with`.
        except BaseException as e:  #: Ghi lại lỗi rồi ném tiếp, không nuốt lỗi của người khác.
            loi = f"{type(e).__name__}: {e}"
            raise
        finally:  #: Có lỗi hay không cũng đóng span và trả lại span cha.
            self.dang.reset(the)
            self.xong.append({"id": id, "cha": cha, "ten": ten, "dau": dau, "cuoi": self.dong_ho(), "loi": loi, "tt": s.tt})
