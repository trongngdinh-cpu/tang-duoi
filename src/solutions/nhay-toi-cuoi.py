def toi_duoc(ds):
    xa = 0
    for i, x in enumerate(ds):
        if i > xa:
            return False
        xa = max(xa, i + x)
    return True
