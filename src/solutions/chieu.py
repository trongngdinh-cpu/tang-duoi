def chieu(a, b):
    k = sum(x * y for x, y in zip(a, b)) / sum(y * y for y in b)
    bong = [k * y for y in b]
    return [bong, [x - p for x, p in zip(a, bong)]]
