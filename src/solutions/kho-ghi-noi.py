import json

class Kho:
    def __init__(self, file):
        self.file, self.d = file, {}
        file.seek(0)
        for dong in file:
            self._ap(json.loads(dong))

    def _ap(self, muc):
        self.d.pop(muc[0], None)
        if len(muc) == 2:
            self.d[muc[0]] = muc[1]

    def _them(self, muc):
        self.file.seek(0, 2)
        self.file.write(json.dumps(muc, ensure_ascii=False) + "\n")
        self._ap(muc)

    def ghi(self, k, v):
        self._them([k, v])

    def doc(self, k):
        return self.d.get(k)

    def xoa(self, k):
        self._them([k])

    def don(self, file_moi):
        for k, v in self.d.items():
            file_moi.write(json.dumps([k, v], ensure_ascii=False) + "\n")
        self.file = file_moi
