class CanBang:
    def __init__(self, may, rng, dong_ho, hong_toi_da=3, nghi=30):
        self.rng, self.dong_ho, self.hong_toi_da, self.nghi = rng, dong_ho, hong_toi_da, nghi
        self.may = {}
        for t in may:
            self.them(t)

    def them(self, ten):
        if ten in self.may:
            self.may[ten]["rut"] = False
        else:
            self.may[ten] = {"viec": 0, "hong": 0, "den": 0, "lan": 0, "rut": False, "dang_thu": False}  #: Mỗi máy: số việc đang chạy, số lần hỏng liền nhau, bị loại tới lúc nào, nghỉ bao lâu, đang rút ra không, có ai đang thử không.

    def rut(self, ten):
        self.may[ten]["rut"] = True  #: Rút máy ra: không nhận khách mới, chờ làm xong việc đang dở rồi mới bỏ.
        if not self.may[ten]["viec"]:
            del self.may[ten]

    def _tt(self, m):
        if m["rut"]:
            return "rut"
        if not m["lan"]:
            return "tot"
        return "loai" if self.dong_ho() < m["den"] else "thu"  #: Trạng thái tính từ đồng hồ, không cần hẹn giờ.

    def trang_thai(self):
        return {t: (self._tt(m), m["viec"]) for t, m in self.may.items()}

    def chon(self):
        tt = {t: self._tt(m) for t, m in self.may.items()}
        ds = [t for t, x in tt.items() if x == "tot" or (x == "thu" and not self.may[t]["dang_thu"])]  #: Những máy được chọn: máy tốt, hoặc máy đang thử lại mà chưa có ai thử.
        con = [t for t, x in tt.items() if x != "rut"]
        if not ds and con and all(tt[t] == "loai" for t in con):  #: Mọi máy đều bị loại thì cứ dùng hết, còn hơn từ chối tất cả khách.
            ds = con
        if not ds:
            return None
        if len(ds) == 1:
            ten = ds[0]
        else:
            a, b = self.rng.sample(ds, 2)  #: Bốc hai máy ngẫu nhiên, chọn máy ít việc hơn.
            ten = a if self.may[a]["viec"] <= self.may[b]["viec"] else b
        m = self.may[ten]
        m["viec"] += 1
        if tt[ten] == "thu":
            m["dang_thu"] = True
        return ten

    def xong(self, ten, ok):
        m = self.may.get(ten)
        if m is None:
            return
        m["viec"] = max(0, m["viec"] - 1)  #: Trả lại một việc. `max` để không bao giờ xuống âm.
        tt = self._tt(m)
        if tt == "rut":
            if not m["viec"]:
                del self.may[ten]
        elif tt == "tot":  #: Máy đang tốt mà hỏng đủ số lần liền nhau thì bị loại một thời gian.
            m["hong"] = 0 if ok else m["hong"] + 1  #: Thành công một lần là xóa sổ. Phải hỏng **liền nhau** mới bị loại.
            if m["hong"] >= self.hong_toi_da:
                m["lan"] = self.nghi
                m["den"] = self.dong_ho() + m["lan"]
        elif tt == "thu" and m["dang_thu"]:  #: Máy đang được thử lại: chỉ kết quả của **người thử** mới quyết định.
            m["dang_thu"] = False
            if ok:
                m["hong"] = m["lan"] = m["den"] = 0  #: Thử thành công: trở lại bình thường.
            else:
                m["lan"] = min(2 * m["lan"], 16 * self.nghi)  #: Thử vẫn hỏng: nghỉ gấp đôi lần trước, có trần.
                m["den"] = self.dong_ho() + m["lan"]
