class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def to_tien(goc, a, b):
    while True:
        if a < goc.val and b < goc.val:  #: Cả hai cùng nhỏ hơn thì cùng nằm bên trái.
            goc = goc.left
        elif a > goc.val and b > goc.val:
            goc = goc.right
        else:
            return goc.val  #: Chỗ đầu tiên mà hai số rẽ hai hướng, hoặc một trong hai chính là nút này. Nhờ cây có thứ tự nên chỉ đi một đường từ gốc xuống.
