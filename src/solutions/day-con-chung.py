def chung(a, b):
    truoc = [0] * (len(b) + 1)
    for x in a:
        nay = [0]
        for j, y in enumerate(b, 1):
            nay.append(truoc[j - 1] + 1 if x == y else max(truoc[j], nay[-1]))  #: Hai chữ giống nhau thì nối thêm vào kết quả ở góc chéo. Khác nhau thì bỏ một chữ ở một trong hai bên, lấy bên tốt hơn.
        truoc = nay
    return truoc[-1]
