def gan_bang(a, b):
    return abs(a - b) <= 1e-9 * max(abs(a), abs(b))
