def dem(d, h, T, hk=None):
    hk = hk or h
    return 2 * d * d + 2 * d * (hk * d // h), h * T * T
