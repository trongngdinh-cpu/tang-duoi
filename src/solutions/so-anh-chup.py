import json
import re

UUID = re.compile(r"\b[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}\b")
LUC = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?")

def giong(cu, moi, che=()):
    def sach(x):
        if isinstance(x, dict):
            return {k: "<che>" if k in che else sach(v) for k, v in x.items()}  #: Che các trường hay đổi, như thời gian hoặc mã ngẫu nhiên, ở cả hai bên trước khi so.
        if isinstance(x, list):
            return [sach(v) for v in x]
        return LUC.sub("<luc>", UUID.sub("<uuid>", x)) if isinstance(x, str) else x

    def so(a, b, d):
        if isinstance(a, dict) and isinstance(b, dict):
            ra = []
            for k in sorted(a.keys() | b.keys()):
                con = f"{d}.{k}" if d else k  #: Mang theo đường dẫn, để báo đúng chỗ khác nhau thay vì chỉ nói "không giống".
                ra += so(a[k], b[k], con) if k in a and k in b else [con]
            return ra
        if isinstance(a, list) and isinstance(b, list):
            ra = [f"{d}.dai" if d else "dai"] if len(a) != len(b) else []
            for i, (x, y) in enumerate(zip(a, b)):
                ra += so(x, y, f"{d}[{i}]")
            return ra
        return [] if type(a) is type(b) and a == b else [d]  #: So cả kiểu, vì trong Python `1 == True` là đúng.

    return so(sach(json.loads(cu)), sach(json.loads(moi)), "")
