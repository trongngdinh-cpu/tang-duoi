class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def hop_le(goc):
    def xet(nut, lo, hi):
        if nut is None:
            return True
        return lo < nut.val < hi and xet(nut.left, lo, nut.val) and xet(nut.right, nut.val, hi)

    return xet(goc, float("-inf"), float("inf"))
