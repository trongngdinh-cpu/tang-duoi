def khoang_cach(a, b):
    truoc = list(range(len(b) + 1))  #: Hàng đầu tiên của bảng: 0, 1, 2, ...
    for i, x in enumerate(a, 1):
        nay = [i]  #: Ô đầu của mỗi hàng.
        for j, y in enumerate(b, 1):
            nay.append(truoc[j - 1] if x == y else 1 + min(truoc[j - 1], truoc[j], nay[-1]))  #: `truoc[j - 1]` là ô chéo, `truoc[j]` là ô trên, `nay[-1]` là ô trái vừa tính xong.
        truoc = nay  #: Chỉ giữ hai hàng.
    return truoc[-1]  #: Ô góc dưới bên phải.
