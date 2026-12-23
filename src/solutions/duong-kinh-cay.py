class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def duong_kinh(goc):
    tot = 0

    def cao(nut):
        nonlocal tot
        if nut is None:
            return 0
        t, p = cao(nut.left), cao(nut.right)  #: Hỏi mỗi con: từ đó đi xuống được bao xa.
        tot = max(tot, t + p)  #: Đường dài nhất **đi qua nút này** là nhánh trái cộng nhánh phải. Nó có thể nằm sâu bên trong, không cần qua gốc.
        return 1 + max(t, p)  #: Trả lên cha thì chỉ chọn được một nhánh, vì đường đi không rẽ đôi.

    cao(goc)
    return tot
