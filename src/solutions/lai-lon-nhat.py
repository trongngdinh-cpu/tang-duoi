def lai(gia):
    tot, thap = 0, float("inf")
    for g in gia:
        thap = min(thap, g)
        tot = max(tot, g - thap)
    return tot
