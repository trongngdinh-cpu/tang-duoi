class Chat:
    def __init__(self, gui, ngu, model, system="", max_tokens=500, so_lan=4):
        self.tin, self.vao, self.ra = [], 0, 0
        self.gui, self.ngu, self.so_lan = gui, ngu, so_lan
        self.goc = {"model": model, "max_tokens": max_tokens} | ({"system": system} if system else {})

    def _goi(self, body):
        for k in range(self.so_lan):
            ma, r = self.gui(body)
            if ma == 200:
                return r
            if ma != 429 and ma < 500:
                raise ValueError(f"request bị từ chối: {ma}")
            if k < self.so_lan - 1:
                self.ngu(2 ** k)
        raise RuntimeError(f"hỏng cả {self.so_lan} lần, mã cuối {ma}")

    def hoi(self, chu):
        tin = [*self.tin, {"role": "user", "content": chu}]
        r = self._goi(self.goc | {"messages": tin})
        self.vao += r["usage"]["input_tokens"]
        self.ra += r["usage"]["output_tokens"]
        if r["stop_reason"] == "max_tokens":
            raise ValueError("câu trả lời bị cắt ngang, tăng max_tokens")
        dap = "".join(b["text"] for b in r["content"] if b["type"] == "text")
        self.tin = [*tin, {"role": "assistant", "content": dap}]
        return dap
