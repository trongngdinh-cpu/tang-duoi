class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def them(goc, x):
    if goc is None:
        return Nut(x)  #: Đi tới chỗ trống thì đó là chỗ của nút mới.
    if x < goc.val:
        goc.left = them(goc.left, x)  #: Gán lại nhánh con bằng thứ hàm trả về. Đa số trường hợp là gán lại chính nó, chỉ ở đáy mới là nút mới.
    elif x > goc.val:
        goc.right = them(goc.right, x)
    return goc  #: Bằng nhau thì không làm gì, cây tìm kiếm ở bài này không chứa số trùng.
