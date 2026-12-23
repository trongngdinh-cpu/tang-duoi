import inspect
import typing
from dataclasses import MISSING, fields, is_dataclass

class Loi(Exception):
    def __init__(self, ma, chi_tiet):
        self.ma, self.chi_tiet = ma, chi_tiet


def khop(mau, duong):
    a, b = mau.split("/"), duong.split("/")  #: Cắt mẫu và đường dẫn thành từng khúc theo dấu `/`.
    if len(a) != len(b):
        return None
    ra = {}
    for x, y in zip(a, b):
        if x.startswith("{") and y:  #: Khúc dạng `{ten}` thì khớp với mọi thứ, trừ chuỗi rỗng.
            ra[x[1:-1]] = y
        elif x != y:
            return None
    return ra


def doi(chu, kieu):
    if kieu is bool:
        return {"true": True, "1": True, "false": False, "0": False}[chu.lower()]  #: `bool("false")` ra `True`, nên phải tự đổi. Chữ lạ thì `KeyError`, và nơi gọi biến nó thành lỗi 422.
    return kieu(chu) if kieu in (int, float) else chu


class App:
    def __init__(self):
        self.ds = []

    def duong(self, method, mau):
        def gan(f):  #: Decorator chỉ ghi hàm vào danh sách rồi trả lại nguyên vẹn.
            self.ds.append((method, mau, f))
            return f
        return gan

    def goi(self, method, duong, query=None, body=None):
        co = False
        for m, mau, f in self.ds:
            ts = khop(mau, duong)
            if ts is None:
                continue
            co = True  #: Đường dẫn có tồn tại. Nếu sai phương thức thì là 405, không phải 404.
            if m == method:
                return self._chay(f, ts, query or {}, body or {})
        return (405, {"detail": "Method Not Allowed"}) if co else (404, {"detail": "Not Found"})

    def _chay(self, f, ts, query, body):
        kieu, doi_so, loi = typing.get_type_hints(f), {}, []  #: Đọc type hint của hàm. Đây là chỗ "phép màu" của FastAPI.
        for ten, p in inspect.signature(f).parameters.items():
            k = kieu.get(ten, str)
            if ten not in ts and is_dataclass(k):  #: Kiểu là một dataclass thì lấy từ thân request.
                truong = {}
                for o in fields(k):
                    if o.name not in body:
                        if o.default is MISSING and o.default_factory is MISSING:  #: Thiếu mà không có mặc định thì là lỗi. Gom **mọi** lỗi lại rồi mới báo một lần.
                            loi.append({"loc": ["body", o.name], "msg": "thiếu"})
                        continue
                    v = body[o.name]  #: Kiểm kiểu từng trường. Chỉ nới cho số nguyên vào chỗ cần số thực.
                    if type(v) is o.type or (o.type is float and type(v) is int):
                        truong[o.name] = v
                    else:
                        loi.append({"loc": ["body", o.name], "msg": f"cần {o.type.__name__}"})
                if not loi:
                    doi_so[ten] = k(**truong)
                continue
            noi, kho = ("path", ts) if ten in ts else ("query", query)  #: Có tên trong đường dẫn thì lấy ở đó, còn lại lấy sau dấu `?`.
            if ten in kho:
                try:
                    doi_so[ten] = doi(kho[ten], k)
                except (ValueError, KeyError):
                    loi.append({"loc": [noi, ten], "msg": f"cần {k.__name__}"})
            elif p.default is inspect.Parameter.empty:
                loi.append({"loc": [noi, ten], "msg": "thiếu"})
        if loi:  #: Có lỗi thì trả 422, hàm chính không chạy.
            return 422, {"detail": loi}
        try:
            return 200, f(**doi_so)
        except Loi as e:  #: Lỗi có chủ ý, như 404 hay 401.
            return e.ma, {"detail": e.chi_tiet}
        except Exception:
            return 500, {"detail": "Internal Server Error"}  #: Lỗi bất ngờ: không đưa chi tiết ra ngoài, vì có thể lộ bí mật.
