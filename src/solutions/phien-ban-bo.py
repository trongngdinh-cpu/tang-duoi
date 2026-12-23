import hashlib
import json
from copy import deepcopy

class Bo:
    def __init__(self):
        self.ban = {}

    def luu(self, muc):
        ma = hashlib.sha256(json.dumps(muc, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:8]  #: Mã lấy từ chính nội dung, nên hai bộ giống hệt thì luôn cùng mã.
        self.ban.setdefault(ma, deepcopy(muc))
        return ma

    def lay(self, ma):
        return deepcopy(self.ban[ma])

    def khac(self, a, b):
        x, y = self.ban[a], self.ban[b]
        chung = sorted(x.keys() & y.keys())
        hoi = [i for i in chung if x[i]["hoi"] != y[i]["hoi"]]
        return {"them": sorted(y.keys() - x.keys()), "bo": sorted(x.keys() - y.keys()),
                "doi_dap": [i for i in chung if i not in hoi and x[i]["dap"] != y[i]["dap"]], "doi_hoi": hoi}

    def so(self, a, diem_a, b, diem_b):
        k, x = self.khac(a, b), self.ban[a]
        giu = [i for i in x if i in self.ban[b] and i not in k["doi_dap"] + k["doi_hoi"] and i in diem_a and i in diem_b]  #: Chỉ so trên những câu không hề đổi ở cả hai phiên bản. Đề đã khác thì điểm không so được.
        if not giu:
            raise ValueError("hai phiên bản không có câu nào chung để so")
        return round(sum(diem_a[i] for i in giu) / len(giu), 4), round(sum(diem_b[i] for i in giu) / len(giu), 4), len(giu)
