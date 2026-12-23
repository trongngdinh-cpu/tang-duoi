class Nut:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

def xoa(dau, k):
    gia = Nut(0, dau)  #: Nút giả đứng trước đầu, để xóa chính nút đầu tiên cũng không phải xử lý riêng.
    truoc = sau = gia
    for _ in range(k):  #: Cho con trỏ trước đi trước k bước. Khi nó tới cuối thì con trỏ sau đứng ngay trước nút cần xóa.
        truoc = truoc.next
    while truoc.next:
        truoc, sau = truoc.next, sau.next
    sau.next = sau.next.next
    return gia.next  #: Trả về nút sau nút giả, vì đầu danh sách có thể đã đổi.
