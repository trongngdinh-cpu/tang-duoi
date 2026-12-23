import random

def lon_thu_k(ds, k):
    while True:  #: Giống quick sort nhưng chỉ đi tiếp vào **một** bên, nên trung bình là O(n).
        moc = random.choice(ds)
        lon = [x for x in ds if x > moc]
        bang = sum(x == moc for x in ds)
        if k <= len(lon):
            ds = lon
        elif k <= len(lon) + bang:  #: Rơi vào nhóm bằng mốc thì xong luôn.
            return moc
        else:
            k -= len(lon) + bang  #: Đi vào bên nhỏ hơn thì phải trừ đi số người đã đứng trước.
            ds = [x for x in ds if x < moc]
