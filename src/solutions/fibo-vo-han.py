def fibo():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def lay(n, it):
    it = iter(it)
    ra = []
    for _ in range(n):
        try:
            ra.append(next(it))
        except StopIteration:
            break
    return ra
