class Nut:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

def co_vong(dau):
    cham = nhanh = dau
    while nhanh and nhanh.next:
        cham, nhanh = cham.next, nhanh.next.next  #: Một con đi một bước, một con đi hai bước. Trong vòng tròn thì khoảng cách giảm đúng 1 mỗi lần, nên chắc chắn gặp nhau.
        if cham is nhanh:  #: So bằng `is`, vì hai nút khác nhau có thể chứa cùng giá trị.
            return True
    return False
