import math

def so(k, p):
    if k == 0:
        return 0.0
    return k * math.log(p) if p > 0 else -math.inf

def log_lik(p, ngua, sap):
    return so(ngua, p) + so(sap, 1 - p)
