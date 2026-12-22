class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def to_tien(goc, a, b):
    while True:
        if a < goc.val and b < goc.val:
            goc = goc.left
        elif a > goc.val and b > goc.val:
            goc = goc.right
        else:
            return goc.val
