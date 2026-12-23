class Khach:
    def __init__(self, may_chu, dong_ho):
        self.may_chu, self.dong_ho, self.nho, self.hong = may_chu, dong_ho, {}, set()

    def _lay(self, mc):
        if mc in self.nho and self.dong_ho() < self.nho[mc][0]:  #: Danh sách còn hạn thì dùng lại, khỏi hỏi.
            return self.nho[mc][1]
        gui = self.may_chu[mc]
        r = gui("tools/list", {})
        han, ds = self.dong_ho() + r.get("ttlMs", 0) / 1000, list(r["tools"])
        while r.get("nextCursor"):  #: Danh sách dài được chia trang, phải lấy cho hết.
            r = gui("tools/list", {"cursor": r["nextCursor"]})
            ds += r["tools"]
        self.nho[mc] = han, [t | {"name": f"{mc}__{t['name']}"} for t in ds]  #: Gắn tên máy chủ vào trước, để hai máy có công cụ trùng tên không lẫn nhau.
        return self.nho[mc][1]

    def cong_cu(self):
        ra = []
        for mc in self.may_chu:
            try:
                ra += self._lay(mc)
                self.hong.discard(mc)
            except Exception:
                self.hong.add(mc)  #: Một máy chủ hỏng thì vẫn dùng được các máy khác.
        return ra

    def goi(self, ten_day_du, doi_so):
        mc, _, ten = ten_day_du.partition("__")
        if mc not in self.may_chu or not ten:
            return f"lỗi: không có công cụ {ten_day_du}", True
        r = self.may_chu[mc]("tools/call", {"name": ten, "arguments": doi_so})
        return "\n".join(c["text"] for c in r["content"] if c["type"] == "text"), r.get("isError", False)
