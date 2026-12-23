from copy import deepcopy

class HangDuyet:
    def __init__(self, ham, han=3600):
        self.ham, self.han, self.yc = ham, han, {}

    def xin(self, ten, doi_so, luc, vi_sao=""):
        id = len(self.yc) + 1
        self.yc[id] = {"id": id, "ten": ten, "doi_so": deepcopy(doi_so), "vi_sao": vi_sao, "xin_luc": luc, "kq": None}  #: `deepcopy` khóa chặt tham số tại lúc xin: agent có sửa dict của nó sau đó cũng không ảnh hưởng.
        return id

    def cho(self):
        return [deepcopy({k: y[k] for k in ("id", "ten", "doi_so", "vi_sao")}) for y in self.yc.values() if y["kq"] is None]  #: Đưa bản sao cho người duyệt xem, chỉ những yêu cầu chưa trả lời.

    def tra_loi(self, id, y, luc, sua=None, ly_do=""):
        yc = self.yc[id]
        if yc["kq"] is None:  #: Mỗi yêu cầu chỉ được quyết **một lần**. Bấm hai lần thì lần sau nhận lại đúng kết quả cũ, không chạy thêm.
            if y not in ("dong_y", "tu_choi"):
                raise ValueError(f"không hiểu câu trả lời {y!r}")
            yc["kq"] = self._quyet(yc, y, luc, sua, ly_do)
        return yc["kq"]

    def _quyet(self, yc, y, luc, sua, ly_do):
        if luc - yc["xin_luc"] >= self.han:  #: Để quá lâu thì tình hình đã khác, phải xin lại.
            return {"trang_thai": "het_han", "kq": None, "da_sua": False}
        if y == "tu_choi":  #: Lý do từ chối được trả về cho agent đọc.
            return {"trang_thai": "tu_choi", "kq": ly_do, "da_sua": False}
        try:
            tt, kq = "xong", self.ham[yc["ten"]](**(yc["doi_so"] if sua is None else sua))  #: Chạy với đúng tham số đã duyệt, hoặc bản người duyệt đã sửa.
        except Exception as e:
            tt, kq = "loi", f"{type(e).__name__}: {e}"
        return {"trang_thai": tt, "kq": kq, "da_sua": sua is not None}
