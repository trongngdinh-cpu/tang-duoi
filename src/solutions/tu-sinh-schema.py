import inspect
from typing import get_args, get_origin, get_type_hints

def kieu(t):
    if get_origin(t) is list:
        return {"type": "array", "items": kieu(get_args(t)[0])}
    return {"type": {str: "string", int: "integer", float: "number", bool: "boolean"}[t]}

def schema(f):
    mo_ta = inspect.getdoc(f)
    if not mo_ta:
        raise ValueError(f"hàm {f.__name__} chưa có docstring")  #: Docstring là thứ duy nhất model đọc để biết khi nào nên dùng hàm. Thiếu thì không cho đăng ký.
    t, ts = get_type_hints(f), inspect.signature(f).parameters
    return {"name": f.__name__, "description": mo_ta,
            "input_schema": {"type": "object", "properties": {k: kieu(t[k]) for k in ts}, "required": [k for k, p in ts.items() if p.default is p.empty]}}  #: Tham số có giá trị mặc định thì không bắt buộc.
