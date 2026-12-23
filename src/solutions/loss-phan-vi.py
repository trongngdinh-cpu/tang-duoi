def pinball(that, du_doan, q):
    return sum(max(q * (t - d), (q - 1) * (t - d)) for t, d in zip(that, du_doan)) / len(that)
