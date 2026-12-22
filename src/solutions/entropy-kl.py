import math

def do(p, q):
    h = -sum(a * math.log2(a) for a in p if a > 0)
    c = sum(a * (-math.log2(b) if b > 0 else math.inf) for a, b in zip(p, q) if a > 0)
    return h + 0.0, c, c - h
