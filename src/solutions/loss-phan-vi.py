def pinball(that, doan, q):
    return sum(max(q * (t - d), (q - 1) * (t - d)) for t, d in zip(that, doan)) / len(that)
