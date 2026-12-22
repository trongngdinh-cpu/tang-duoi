class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def duong_kinh(goc):
    tot = 0

    def cao(nut):
        nonlocal tot
        if nut is None:
            return 0
        t, p = cao(nut.left), cao(nut.right)
        tot = max(tot, t + p)
        return 1 + max(t, p)

    cao(goc)
    return tot
