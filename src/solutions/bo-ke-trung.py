def bo_trung(ds):
    ra = []
    for x in ds:
        if not ra or x != ra[-1]:  #: `not ra` đứng trước để che chắn: list đang rỗng thì `or` dừng luôn, không chạy tới `ra[-1]` để rồi báo lỗi.
            ra.append(x)
    return ra
