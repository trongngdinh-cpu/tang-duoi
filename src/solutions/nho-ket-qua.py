def nho(f):
    da = {}

    def boc(*args):
        if args not in da:
            da[args] = f(*args)
        return da[args]
    return boc
