class BangBam:
    def __init__(self):
        self.ngan = [[] for _ in range(8)]
        self.n = 0

    def _ngan_cua(self, key):
        return self.ngan[hash(key) % len(self.ngan)]

    def dat(self, key, value):
        ngan = self._ngan_cua(key)
        for cap in ngan:
            if cap[0] == key:
                cap[1] = value
                return
        ngan.append([key, value])
        self.n += 1
        if self.n > len(self.ngan):
            cu = self.ngan
            self.ngan = [[] for _ in range(2 * len(cu))]
            for ngan in cu:
                for cap in ngan:
                    self._ngan_cua(cap[0]).append(cap)

    def lay(self, key, mac_dinh=None):
        for k, v in self._ngan_cua(key):
            if k == key:
                return v
        return mac_dinh

    def xoa(self, key):
        ngan = self._ngan_cua(key)
        for i, (k, _) in enumerate(ngan):
            if k == key:
                ngan.pop(i)
                self.n -= 1
                return
        raise KeyError(key)

    def __len__(self):
        return self.n
