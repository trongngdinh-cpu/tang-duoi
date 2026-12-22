from itertools import zip_longest

def shape_chung(a, b):
    ra = []
    for x, y in zip_longest(reversed(a), reversed(b), fillvalue=1):
        if x != y and x != 1 and y != 1:
            return None
        ra.append(y if x == 1 else x)
    return tuple(reversed(ra))
