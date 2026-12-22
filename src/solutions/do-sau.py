class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def do_sau(goc):
    if goc is None:
        return 0
    return 1 + max(do_sau(goc.left), do_sau(goc.right))
