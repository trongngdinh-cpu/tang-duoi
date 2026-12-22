def chuyen_vi(m):
    if not m:
        return []
    return [[hang[j] for hang in m] for j in range(len(m[0]))]
