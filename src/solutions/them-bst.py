class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def them(goc, x):
    if goc is None:
        return Nut(x)
    if x < goc.val:
        goc.left = them(goc.left, x)
    elif x > goc.val:
        goc.right = them(goc.right, x)
    return goc
