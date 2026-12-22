def co_chung(a, b):
    trong_b = set(b)
    return any(x in trong_b for x in a)
