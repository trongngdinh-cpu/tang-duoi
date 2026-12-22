import random

def boc(dong, k, hat):
    r, giu = random.Random(hat), []
    for i, x in enumerate(dong):
        if i < k:
            giu.append(x)
        else:
            j = r.randrange(i + 1)
            if j < k:
                giu[j] = x
    return giu
