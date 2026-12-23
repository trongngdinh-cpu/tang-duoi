so = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)  #: Trong Python `True` cũng là `int`, nên phải loại ra bằng tay.
KIEU = {"object": lambda x: isinstance(x, dict), "array": lambda x: isinstance(x, list), "string": lambda x: isinstance(x, str),
        "number": so, "integer": lambda x: so(x) and x == int(x), "boolean": lambda x: isinstance(x, bool), "null": lambda x: x is None}

def kiem(x, s, duong="$"):
    if "type" in s:
        ks = s["type"] if isinstance(s["type"], list) else [s["type"]]
        if not any(KIEU[k](x) for k in ks):
            return [(duong, "type")]  #: Sai kiểu thì dừng ở đây, kiểm tiếp bên trong không còn nghĩa.
    ra = []
    if "enum" in s and x not in s["enum"]:
        ra.append((duong, "enum"))
    if so(x):
        ra += [(duong, "min")] * ("minimum" in s and x < s["minimum"]) + [(duong, "max")] * ("maximum" in s and x > s["maximum"])
    if isinstance(x, dict):
        ra += [(f"{duong}.{k}", "required") for k in s.get("required", []) if k not in x]
        for k, v in x.items():
            if k in s.get("properties", {}):
                ra += kiem(v, s["properties"][k], f"{duong}.{k}")  #: Đi sâu vào từng trường, mang theo đường dẫn để báo lỗi đúng chỗ. Đưa danh sách này lại cho model thì nó tự sửa được.
            elif s.get("additionalProperties") is False:
                ra.append((f"{duong}.{k}", "extra"))
    if isinstance(x, list) and "items" in s:
        for i, v in enumerate(x):
            ra += kiem(v, s["items"], f"{duong}[{i}]")
    return ra
