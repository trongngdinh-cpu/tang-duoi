"""Từ hàm Python ra mô tả công cụ, kiểm đối số, chạy, và cắt kết quả."""
import asyncio
import inspect
import json
import typing

LOAI = {str: "string", int: "integer", float: "number", bool: "boolean"}


class CongCu:
    def __init__(self, ham, toi_da: int = 4000):
        self.ham, self.ten, self.toi_da = ham, ham.__name__, toi_da
        kieu, ts = typing.get_type_hints(ham), inspect.signature(ham).parameters
        self.kieu = {k: kieu.get(k, str) for k in ts}
        self.can = [k for k, p in ts.items() if p.default is inspect.Parameter.empty]
        self.mo_ta = {"name": self.ten, "description": inspect.getdoc(ham) or "", "input_schema": {
            "type": "object", "properties": {k: {"type": LOAI[t]} for k, t in self.kieu.items()}, "required": self.can}}

    def loi_doi_so(self, d: dict) -> str | None:
        for k in d:
            if k not in self.kieu:
                return f"{self.ten} không có tham số {k!r}, chỉ có {list(self.kieu)}"
        for k in self.can:
            if k not in d:
                return f"thiếu tham số {k!r}"
        for k, v in d.items():
            t = self.kieu[k]
            if type(v) is not t and not (t is float and type(v) is int):
                return f"{k} phải là {LOAI[t]}, nhận được {json.dumps(v, ensure_ascii=False)}"
        return None

    async def chay(self, d: dict) -> tuple[str, bool]:
        """Trả về (chữ cho model đọc, có lỗi không). Không bao giờ ném lỗi ra ngoài."""
        if loi := self.loi_doi_so(d):
            return loi, True
        try:
            r = self.ham(**d)
            if inspect.isawaitable(r):
                r = await asyncio.wait_for(r, 30)
        except Exception as e:
            return f"{type(e).__name__}: {e}", True
        s = r if isinstance(r, str) else json.dumps(r, ensure_ascii=False)
        return (s if len(s) <= self.toi_da else s[:self.toi_da] + f"\n[cắt bớt, còn {len(s) - self.toi_da} ký tự]"), False
