from math import prod

def deu(shape):
    return tuple(prod(shape[i + 1:]) for i in range(len(shape)))  #: Muốn qua một bước ở trục này thì phải nhảy bấy nhiêu ô trong bộ nhớ.

def doi_cach_doc(shape, stride, phep, *doi):
    if phep == "transpose":
        s, t = list(shape), list(stride)
        i, j = doi
        s[i], s[j], t[i], t[j] = s[j], s[i], t[j], t[i]  #: `transpose` chỉ đổi cách đọc, không dời một số nào.
        return tuple(s), tuple(t)
    if phep == "expand":
        return (doi[0], *shape), (0, *stride)  #: Stride bằng 0: đọc đi đọc lại cùng một chỗ.
    moi = tuple(doi[0])
    lien = all(n == 1 or a == b for n, a, b in zip(shape, stride, deu(shape)))  #: Dữ liệu còn nằm đúng thứ tự thì `view` mới dùng được. Vừa `transpose` xong thì không, phải chép ra (`reshape`).
    return (moi, deu(moi)) if lien and prod(moi) == prod(shape) else None
