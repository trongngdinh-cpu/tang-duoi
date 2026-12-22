from functools import wraps


def dem_lan(f):
    @wraps(f)
    def boc(*args, **kwargs):
        boc.so_lan += 1
        return f(*args, **kwargs)
    boc.so_lan = 0
    return boc
