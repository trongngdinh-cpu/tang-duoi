import math

def giai_thich(p, w, tang):
    k = math.exp(w * tang)
    o = p / (1 - p) * k
    return k, o / (1 + o)
