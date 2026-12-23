import numpy as np

def dpo(tot, xau, tot_goc, xau_goc, beta):
    x = beta * ((tot - tot_goc) - (xau - xau_goc))
    g = -beta * np.exp(-np.logaddexp(0, x)) / len(x)
    return float(np.logaddexp(0, -x).mean()), g, -g, float((x > 0).mean())
