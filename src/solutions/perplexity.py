from math import exp, log

def perplexity(p):
    if min(p) <= 0:
        return float("inf")
    return round(exp(-sum(map(log, p)) / len(p)), 4)
