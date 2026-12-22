def tao_may_dem(buoc=1):
    dem = 0

    def tang():
        nonlocal dem
        dem += buoc
        return dem
    return tang
