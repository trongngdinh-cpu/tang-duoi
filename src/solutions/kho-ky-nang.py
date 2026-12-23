class Kho:
    def __init__(self):
        self.kho, self.ns = {}, {}

    @staticmethod
    def _thu(ns, ten, thu):
        for doi_so, can in thu:
            try:
                ra = ns[ten](*doi_so)
            except Exception as e:
                return f"hỏng: {type(e).__name__}"
            if ra != can:
                return f"sai: {ten}({', '.join(map(repr, doi_so))}) ra {ra!r}, cần {can!r}"
        return None

    def them(self, ten, code, thu):
        if not thu:
            return "chưa có ca thử"
        rieng = {}
        try:
            exec(code, rieng)
        except Exception as e:
            return f"hỏng: {type(e).__name__}"
        if ten not in rieng:
            return f"không định nghĩa {ten}"
        moi, ns = self.kho | {ten: (code, thu)}, {}
        for c, _ in moi.values():
            exec(c, ns)
        if loi := self._thu(ns, ten, thu):
            return loi
        hong = [t for t, (_, ca) in moi.items() if t != ten and self._thu(ns, t, ca)]
        if hong:
            return f"làm hỏng: {', '.join(hong)}"
        self.kho, self.ns = moi, ns
        return "ok"

    def goi(self, ten, *a):
        return self.ns[ten](*a)

    def ten(self):
        return list(self.kho)
