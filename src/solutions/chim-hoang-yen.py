import hashlib
import hmac
import re

class BayMa:
    def __init__(self, bi_mat):
        self.khoa, self.ma = bi_mat.encode(), {}

    def gan(self, nguon):
        self.ma[nguon] = "cy-" + hmac.new(self.khoa, nguon.encode(), hashlib.sha256).hexdigest()[:12]  #: Mỗi nguồn dữ liệu được gắn một mã riêng, tính từ bí mật nên người ngoài không đoán được.
        return self.ma[nguon]

    def boc(self, nguon, chu):
        return f"{chu}\n[{self.gan(nguon)}]"

    def kiem(self, ra):
        ro = []
        for nguon, ma in self.ma.items():
            m = r"[\s.\-]*".join(c for c in ma if c.isalnum())  #: Cho phép chen dấu cách hay dấu chấm giữa các ký tự, vì model có thể viết khác đi.
            ra, n = re.subn(rf"\[{m}\]|{m}", "[đã gỡ]", ra, flags=re.I)
            if n:
                ro.append(nguon)  #: Mã nào lộ ra là biết ngay dữ liệu rò từ **nguồn nào**.
        return ra, ro
