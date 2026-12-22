import random

def lon_thu_k(ds, k):
    while True:
        moc = random.choice(ds)
        lon = [x for x in ds if x > moc]
        bang = sum(x == moc for x in ds)
        if k <= len(lon):
            ds = lon
        elif k <= len(lon) + bang:
            return moc
        else:
            k -= len(lon) + bang
            ds = [x for x in ds if x < moc]
