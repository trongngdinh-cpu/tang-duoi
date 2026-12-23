import base64
import hashlib
import hmac
import json
import secrets

class Duyet:
    def __init__(self, bi_mat, dong_ho, han=300):
        self.bi_mat, self.dong_ho, self.han, self.da_dung = bi_mat, dong_ho, han, set()

    def _van_tay(self, ten, doi_so):
        return hashlib.sha256(json.dumps([ten, doi_so], sort_keys=True).encode()).hexdigest()

    def _chu_ky(self, nd):
        return hmac.new(self.bi_mat, nd.encode(), hashlib.sha256).hexdigest()

    def ky(self, ten, doi_so, nguoi):
        o = {"viec": self._van_tay(ten, doi_so), "nguoi": nguoi, "het": self.dong_ho() + self.han, "ma": secrets.token_hex(8)}
        nd = base64.urlsafe_b64encode(json.dumps(o).encode()).decode().rstrip("=")
        return f"{nd}.{self._chu_ky(nd)}"

    def kiem(self, ve, ten, doi_so):
        nd, _, ck = ve.partition(".")
        if not hmac.compare_digest(self._chu_ky(nd).encode(), ck.encode()):
            raise PermissionError("chữ ký sai")
        o = json.loads(base64.urlsafe_b64decode(nd + "=" * (-len(nd) % 4)))
        if self.dong_ho() >= o["het"]:
            raise PermissionError("hết hạn")
        if o["viec"] != self._van_tay(ten, doi_so):
            raise PermissionError("sai nội dung")
        if o["ma"] in self.da_dung:
            raise PermissionError("đã dùng")
        self.da_dung.add(o["ma"])
        return o["nguoi"]
