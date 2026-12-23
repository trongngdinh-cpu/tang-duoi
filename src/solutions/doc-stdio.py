import json

def tach(du, manh):
    def doc(d):
        try:
            g = json.loads(d)
        except json.JSONDecodeError:
            return None
        return g if isinstance(g, dict) else None

    *dong, du = (du + manh).split("\n")  #: Mảnh cuối chưa có dấu xuống dòng nên có thể còn dở, giữ lại chờ phần sau.
    return [doc(d) for d in dong if d.strip()], du  #: Dòng hỏng thì trả `None`, các dòng khác vẫn đọc được.
