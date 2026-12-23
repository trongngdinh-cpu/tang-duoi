class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def hop_le(goc):
    def xet(nut, lo, hi):  #: Hàm phụ mang theo khoảng cho phép: nút này phải nằm **giữa** `lo` và `hi`.
        if nut is None:  #: Cây rỗng luôn hợp lệ.
            return True
        return lo < nut.val < hi and xet(nut.left, lo, nut.val) and xet(nut.right, nut.val, hi)  #: Bản thân phải nằm trong khoảng. Xuống trái thì trần hạ xuống bằng giá trị nút này. Xuống phải thì sàn nâng lên.

    return xet(goc, float("-inf"), float("inf"))  #: Gốc không bị ràng buộc gì, nên khoảng là từ âm vô cực tới dương vô cực.
