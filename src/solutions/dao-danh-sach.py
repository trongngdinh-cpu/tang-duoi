class Nut:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

def dao(dau):
    truoc, nay = None, dau  #: `truoc` là phần đã đảo xong, lúc đầu chưa có gì. `nay` là nút đang xét.
    while nay:
        sau = nay.next  #: Giữ phần đuôi lại **trước tiên**.
        nay.next = truoc  #: Quay mũi tên về phía sau.
        truoc = nay  #: Phần đã đảo dài thêm một nút.
        nay = sau  #: Đi tiếp vào phần đuôi đã giữ.
    return truoc  #: `nay` đã là `None`, còn `truoc` đứng ở nút cuối cũ, chính là đầu mới.
