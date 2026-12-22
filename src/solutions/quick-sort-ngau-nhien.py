import random

def sap(ds):
    if len(ds) < 2:
        return ds[:]
    moc = random.choice(ds)
    return sap([x for x in ds if x < moc]) + [x for x in ds if x == moc] + sap([x for x in ds if x > moc])
