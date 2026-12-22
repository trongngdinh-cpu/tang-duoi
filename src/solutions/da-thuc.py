def dao_ham(he_so):
    return [n * a for n, a in enumerate(he_so)][1:] or [0]
