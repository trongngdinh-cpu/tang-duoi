def tach_duoc(s, tu_dien):
    f = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        f[i] = any(len(t) <= i and f[i - len(t)] and s[i - len(t):i] == t for t in tu_dien)
    return f[-1]
