class Nut:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

def co_vong(dau):
    cham = nhanh = dau
    while nhanh and nhanh.next:
        cham, nhanh = cham.next, nhanh.next.next
        if cham is nhanh:
            return True
    return False
