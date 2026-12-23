import random

def nap(n, batch, xao, bo_cuoi, hat):
    tt = range(n)
    if xao:
        tt = list(tt)
        random.Random(hat).shuffle(tt)  #: Xáo thứ tự các **vị trí**, không đụng vào dữ liệu.
    for i in range(0, n, batch):
        if bo_cuoi and i + batch > n:  #: Batch cuối bị lẻ thì có thể bỏ, để mọi batch cùng cỡ.
            return
        yield list(tt[i:i + batch])
