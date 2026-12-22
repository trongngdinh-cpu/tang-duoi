from math import prod

def deu(shape):
    return tuple(prod(shape[i + 1:]) for i in range(len(shape)))

def doi_cach_doc(shape, stride, phep, *doi):
    if phep == "transpose":
        s, t = list(shape), list(stride)
        i, j = doi
        s[i], s[j], t[i], t[j] = s[j], s[i], t[j], t[i]
        return tuple(s), tuple(t)
    if phep == "expand":
        return (doi[0], *shape), (0, *stride)
    moi = tuple(doi[0])
    lien = all(n == 1 or a == b for n, a, b in zip(shape, stride, deu(shape)))
    return (moi, deu(moi)) if lien and prod(moi) == prod(shape) else None
