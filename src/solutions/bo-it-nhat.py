def bo_it(ds):
    giu, het = 0, float("-inf")
    for a, b in sorted(ds, key=lambda k: k[1]):
        if a >= het:
            giu, het = giu + 1, b
    return len(ds) - giu
