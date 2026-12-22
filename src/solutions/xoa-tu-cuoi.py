class Nut:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

def xoa(dau, k):
    gia = Nut(0, dau)
    truoc = sau = gia
    for _ in range(k):
        truoc = truoc.next
    while truoc.next:
        truoc, sau = truoc.next, sau.next
    sau.next = sau.next.next
    return gia.next
