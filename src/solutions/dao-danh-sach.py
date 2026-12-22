class Nut:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

def dao(dau):
    truoc, nay = None, dau
    while nay:
        sau = nay.next
        nay.next = truoc
        truoc = nay
        nay = sau
    return truoc
