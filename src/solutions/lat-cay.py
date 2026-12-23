class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def lat(goc):
    if goc:
        goc.left, goc.right = lat(goc.right), lat(goc.left)  #: Đổi chỗ hai nhánh, mỗi nhánh cũng đã được lật. Vế phải tính xong mới gán, nên không cần biến tạm.
    return goc
