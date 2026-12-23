from collections import Counter

class Cua:
    def __init__(self, ham, luat, hoi_nguoi):
        self.ham, self.luat, self.hoi_nguoi = ham, luat, hoi_nguoi
        self.nhat_ky, self.dem = [], Counter()

    def goi(self, phien, ten, doi_so):
        kq = self._quyet(phien, ten, doi_so)
        self.nhat_ky.append((phien["id"], ten, kq[0]))  #: Việc bị từ chối cũng phải ghi lại.
        return kq

    def _quyet(self, phien, ten, doi_so):
        if ten not in self.luat or ten not in self.ham:  #: Không có trong luật thì từ chối. Mặc định là không cho.
            return "tu choi", "không có quyền"
        l = self.luat[ten]
        try:
            ly_do = l["kiem"](phien, doi_so) if "kiem" in l else None
            d = l.get("duyet", False)
            can = d(phien, doi_so) if callable(d) else d
        except Exception:
            return "tu choi", "lỗi kiểm tra"  #: Lúc kiểm mà lỗi cũng từ chối, không được cho qua.
        if ly_do:
            return "tu choi", ly_do
        if self.dem[phien["id"], ten] >= l.get("toi_da", float("inf")):
            return "tu choi", "hết lượt"
        if can and not self.hoi_nguoi(phien, ten, doi_so):  #: Hỏi người **sau cùng**, khi mọi luật khác đã qua, để không làm phiền vì những việc đằng nào cũng bị chặn.
            return "tu choi", "người dùng không đồng ý"
        try:
            kq = self.ham[ten](**doi_so)
        except Exception as e:
            return "loi", type(e).__name__  #: Chỉ trả tên loại lỗi, không để lộ nội dung bên trong cho model.
        self.dem[phien["id"], ten] += 1
        return "ok", kq
