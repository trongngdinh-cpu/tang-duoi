import json

class Ben:
    def __init__(self, doc, ghi):
        self.cu, self.ghi, self.i, self.tu_nhat_ky = doc(), ghi, 0, 0

    def khoa(self, ten):
        return f"{ten}#{self.i + 1}"

    def buoc(self, ten, f):
        if self.i < len(self.cu):
            dong = self.cu[self.i]
            if dong["ten"] != ten:
                raise RuntimeError(f"bước {self.i + 1} là {ten!r} nhưng nhật ký ghi {dong['ten']!r}")
            self.i += 1
            self.tu_nhat_ky += 1
            return dong["kq"]
        kq = json.loads(json.dumps(f()))
        self.ghi({"ten": ten, "kq": kq})
        self.i += 1
        return kq
