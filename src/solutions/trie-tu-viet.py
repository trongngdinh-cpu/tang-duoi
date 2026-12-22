class Trie:
    def __init__(self):
        self.con, self.het = {}, False

    def them(self, tu):
        nut = self
        for c in tu:
            if c not in nut.con:
                nut.con[c] = Trie()
            nut = nut.con[c]
        nut.het = True

    def _di(self, s):
        nut = self
        for c in s:
            nut = nut.con.get(c)
            if nut is None:
                return None
        return nut

    def co(self, tu):
        nut = self._di(tu)
        return nut is not None and nut.het

    def co_dau(self, p):
        return self._di(p) is not None
