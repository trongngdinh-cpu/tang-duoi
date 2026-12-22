def khoang_cach(a, b):
    truoc = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        nay = [i]
        for j, y in enumerate(b, 1):
            nay.append(truoc[j - 1] if x == y else 1 + min(truoc[j - 1], truoc[j], nay[-1]))
        truoc = nay
    return truoc[-1]
