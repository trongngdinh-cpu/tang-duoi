def tron(a, m, b):
    i, j = m - 1, len(b) - 1
    for k in range(m + len(b) - 1, -1, -1):
        if j < 0:
            break
        if i >= 0 and a[i] > b[j]:
            a[k] = a[i]
            i -= 1
        else:
            a[k] = b[j]
            j -= 1
    return a
