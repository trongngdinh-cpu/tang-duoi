class TimTu:
    def __init__(self):
        self.goc = {}

    def them(self, tu):
        nut = self.goc
        for c in tu:
            nut = nut.setdefault(c, {})  #: Mỗi nút là một dict từ chữ sang nút con. `setdefault` đi xuống, chưa có thì tạo.
        nut["het"] = True  #: Đánh dấu hết từ. Thiếu nó thì `ca` cũng bị coi là một từ chỉ vì có `cam`.

    def tim(self, mau):
        def khop(nut, i):
            if i == len(mau):
                return "het" in nut
            if mau[i] != ".":
                return mau[i] in nut and khop(nut[mau[i]], i + 1)
            return any(khop(con, i + 1) for c, con in nut.items() if c != "het")  #: Dấu chấm thì thử **mọi** nhánh con. Bỏ qua dấu `het`, vì nó không phải là chữ.

        return khop(self.goc, 0)
