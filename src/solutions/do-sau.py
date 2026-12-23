class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def do_sau(goc):
    if goc is None:  #: Cây rỗng cao 0 tầng.
        return 0
    return 1 + max(do_sau(goc.left), do_sau(goc.right))  #: Chính nút này là một tầng, cộng bên nào **cao hơn**. Cây con cũng là cây nên hàm này dùng lại được nguyên vẹn.
