from math import pi

def chu_ky(d, goc=10000.0, keo=1.0):
    return round(2 * pi * keo, 1), round(2 * pi * keo * goc ** ((d - 2) / d), 1)
