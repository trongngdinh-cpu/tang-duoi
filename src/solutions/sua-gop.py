def gop(a, b):
    ra = []
    i = j = 0
    while i < len(a) and j < len(b):  #: Chỉ so được khi cả hai list còn phần tử.
        if a[i] <= b[j]:
            ra.append(a[i])
            i += 1
        else:
            ra.append(b[j])
            j += 1
    return ra + a[i:] + b[j:]  #: Một list hết trước thì list kia vẫn còn đuôi. Bản lỗi quên dòng này nên mất phần cuối. Một trong hai lát cắt luôn rỗng, cộng cả hai cho gọn.
