def max_nguoc(a, b, g):
    if a == b:
        return a, g / 2, g / 2
    return (a, g, 0) if a > b else (b, 0, g)
