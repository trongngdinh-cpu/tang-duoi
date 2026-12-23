def ghi(viec, so_tay=None):  #: `None` ở đây nghĩa là "người gọi không đưa gì".
    if so_tay is None:
        so_tay = []  #: List được tạo ở **mỗi lần gọi**. Viết `so_tay=[]` trên dòng `def` thì list chỉ được tạo một lần, và mọi lần gọi dùng chung nó.
    so_tay.append(viec)
    return so_tay
