def so_cach(n, da_tinh=None):
    if da_tinh is None:
        da_tinh = {}
    if n <= 1:
        return 1
    if n not in da_tinh:
        da_tinh[n] = so_cach(n - 1, da_tinh) + so_cach(n - 2, da_tinh)
    return da_tinh[n]
