from bisect import bisect_left, insort

class VongBam:
    def __init__(self, cac_may, ban_sao, h):
        self.h, self.k, self.vi_tri, self.chu = h, ban_sao, [], {}
        for m in cac_may:
            self.them(m)

    def _cho(self, may):
        return [self.h(f"{may}#{i}") for i in range(self.k)]

    def them(self, may):
        for x in self._cho(may):
            insort(self.vi_tri, x)
            self.chu[x] = may

    def bo(self, may):
        for x in self._cho(may):
            self.vi_tri.remove(x)
            del self.chu[x]

    def tim(self, key):
        i = bisect_left(self.vi_tri, self.h(key)) % len(self.vi_tri)
        return self.chu[self.vi_tri[i]]
