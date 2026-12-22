from collections import Counter

def lech_doc_lap(cap):
    n = len(cap)
    a, b, c = Counter(x for x, _ in cap), Counter(y for _, y in cap), Counter(cap)
    return max(abs(c[x, y] / n - a[x] * b[y] / n ** 2) for x in a for y in b)
