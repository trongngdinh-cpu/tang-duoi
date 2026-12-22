def holm(ps, alpha=0.05):
    m, ra = len(ps), [False] * len(ps)
    for hang, i in enumerate(sorted(range(m), key=lambda i: ps[i])):
        if ps[i] > alpha / (m - hang):
            break
        ra[i] = True
    return ra
