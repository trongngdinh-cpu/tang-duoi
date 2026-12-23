class Chat:
    def __init__(self, gui, ngu, model, system="", max_tokens=500, so_lan=4):
        self.tin, self.vao, self.ra = [], 0, 0
        self.gui, self.ngu, self.so_lan = gui, ngu, so_lan
        self.goc = {"model": model, "max_tokens": max_tokens} | ({"system": system} if system else {})  #: Phần cố định của mọi request. `|` gộp hai dict, có `system` thì mới thêm.

    def _goi(self, body):
        for k in range(self.so_lan):
            ma, r = self.gui(body)
            if ma == 200:  #: Thành công thì trả về luôn.
                return r
            if ma != 429 and ma < 500:  #: Lỗi do mình gửi sai: thử lại cũng vô ích, báo ngay.
                raise ValueError(f"request bị từ chối: {ma}")
            if k < self.so_lan - 1:  #: Chờ 1, 2, 4 giây. Lần cuối hỏng thì không cần chờ nữa.
                self.ngu(2 ** k)
        raise RuntimeError(f"hỏng cả {self.so_lan} lần, mã cuối {ma}")

    def hoi(self, chu):
        tin = [*self.tin, {"role": "user", "content": chu}]  #: Tạo list **mới**, chưa đụng vào lịch sử thật. Hỏng giữa chừng thì lịch sử vẫn sạch.
        r = self._goi(self.goc | {"messages": tin})
        self.vao += r["usage"]["input_tokens"]  #: Cộng dồn token để biết đã tiêu bao nhiêu.
        self.ra += r["usage"]["output_tokens"]
        if r["stop_reason"] == "max_tokens":  #: Bị cắt ngang thì coi như hỏng, không lưu câu dở vào lịch sử.
            raise ValueError("câu trả lời bị cắt ngang, tăng max_tokens")
        dap = "".join(b["text"] for b in r["content"] if b["type"] == "text")
        self.tin = [*tin, {"role": "assistant", "content": dap}]  #: Mọi thứ êm xuôi rồi mới ghi cả hai lượt.
        return dap
