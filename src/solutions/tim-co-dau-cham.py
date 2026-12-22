class TimTu:
    def __init__(self):
        self.goc = {}

    def them(self, tu):
        nut = self.goc
        for c in tu:
            nut = nut.setdefault(c, {})
        nut["het"] = True

    def tim(self, mau):
        def khop(nut, i):
            if i == len(mau):
                return "het" in nut
            if mau[i] != ".":
                return mau[i] in nut and khop(nut[mau[i]], i + 1)
            return any(khop(con, i + 1) for c, con in nut.items() if c != "het")

        return khop(self.goc, 0)
