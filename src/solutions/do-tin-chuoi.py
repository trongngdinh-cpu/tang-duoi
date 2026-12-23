import math

def do_tin(p, n, bat=0.0, lai=0):
    q = p * sum(((1 - p) * bat) ** k for k in range(lai + 1))
    if q > 1 - 1e-12:
        return 1.0, None
    return round(q ** n, 3), math.floor(math.log(0.5) / math.log(q))
