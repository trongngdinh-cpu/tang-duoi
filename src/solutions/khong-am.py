def khong_am(f):
    def boc(*args, **kwargs):
        return max(0, f(*args, **kwargs))
    return boc
