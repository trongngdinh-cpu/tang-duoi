def khoi(n, b):
    return [(i, j) for ki in range(0, n, b) for kj in range(0, n, b) for i in range(ki, min(ki + b, n)) for j in range(kj, min(kj + b, n))]
