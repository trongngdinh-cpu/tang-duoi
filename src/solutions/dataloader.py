import random

def nap(n, batch, xao, bo_cuoi, hat):
    tt = range(n)
    if xao:
        tt = list(tt)
        random.Random(hat).shuffle(tt)
    for i in range(0, n, batch):
        if bo_cuoi and i + batch > n:
            return
        yield list(tt[i:i + batch])
