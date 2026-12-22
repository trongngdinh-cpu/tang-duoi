def giai(A, b):
    M = [[float(x) for x in h] + [float(v)] for h, v in zip(A, b)]
    n, hang = len(A[0]), 0
    for c in range(n):
        tru = max(range(hang, len(M)), key=lambda i: abs(M[i][c]), default=None)
        if tru is None or abs(M[tru][c]) < 1e-9:
            continue
        M[hang], M[tru] = M[tru], M[hang]
        k = M[hang][c]
        M[hang] = [x / k for x in M[hang]]
        for i in range(len(M)):
            if i != hang:
                k = M[i][c]
                M[i] = [x - k * y for x, y in zip(M[i], M[hang])]
        hang += 1
    if any(all(abs(x) < 1e-9 for x in h[:-1]) and abs(h[-1]) > 1e-9 for h in M):
        return "không có"
    if hang < n:
        return "vô số"
    return [h[-1] for h in M[:n]]
