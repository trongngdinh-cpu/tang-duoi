def gom(nguon, k):
    lo = []  #: Rổ đang gom.
    for x in nguon:  #: Lấy từng món. Nguồn có thể vô hạn nên không được viết `list(nguon)`.
        lo.append(x)
        if len(lo) == k:  #: Vừa đủ là đưa ra ngay, trước khi hỏi món tiếp theo.
            yield lo  #: Đưa cả rổ cho người nhận rồi đứng chờ.
            lo = []  #: Lấy rổ **mới**. Viết `lo.clear()` thì hỏng: nó làm rỗng đúng cái rổ vừa đưa cho người ta.
    if lo:  #: Hết nguồn mà rổ còn đồ thì đưa nốt. Rổ rỗng thì không đưa ra gì.
        yield lo
