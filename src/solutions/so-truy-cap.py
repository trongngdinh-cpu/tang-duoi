import hashlib
import hmac
import json
from copy import deepcopy

class So:
    def __init__(self, khoa):
        self.khoa, self.dong = khoa, []

    def _ma(self, so, muc, truoc):
        return hmac.new(self.khoa, json.dumps([so, muc, truoc], sort_keys=True, ensure_ascii=False).encode(), hashlib.sha256).hexdigest()  #: Mã của mỗi dòng tính từ cả mã của dòng **trước**. Sửa một dòng cũ thì mọi dòng sau đều sai mã.

    def ghi(self, muc):
        so, truoc = self.neo()
        muc = deepcopy(muc)
        self.dong.append({"so": so, "muc": muc, "truoc": truoc, "ma": self._ma(so, muc, truoc)})
        return self.dong[-1]["ma"]

    def kiem(self, neo=None):
        truoc = "0" * 64
        for i, d in enumerate(self.dong):
            if d["so"] != i or d["truoc"] != truoc or not hmac.compare_digest(d["ma"], self._ma(i, d["muc"], truoc)):
                return i  #: Trả về dòng đầu tiên bị hỏng.
            truoc = d["ma"]
        if neo and neo[0]:
            n, ma = neo
            if len(self.dong) < n:  #: Cắt bớt đuôi thì chuỗi vẫn hợp lệ, nên phải đối chiếu với số dòng và mã cuối cất ở nơi khác.
                return len(self.dong)
            if self.dong[n - 1]["ma"] != ma:
                return n - 1
        return None

    def neo(self):
        return len(self.dong), self.dong[-1]["ma"] if self.dong else "0" * 64
