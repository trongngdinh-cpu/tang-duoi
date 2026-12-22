class BaoTin:
    def __init__(self):
        self.d = {}

    def nghe(self, su_kien, ham):
        muc = [ham]
        ds = self.d.setdefault(su_kien, [])
        ds.append(muc)

        def huy():
            ds[:] = [m for m in ds if m is not muc]
        return huy

    def phat(self, su_kien, *args):
        loi = []
        for (ham,) in list(self.d.get(su_kien, [])):
            try:
                ham(*args)
            except Exception as e:
                loi.append(e)
        return loi
