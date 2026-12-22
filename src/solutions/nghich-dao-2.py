def giai(A, b):
    (p, q), (r, s) = A
    det = p * s - q * r
    d1, d2 = b[0] * s - q * b[1], p * b[1] - b[0] * r
    if det:
        return [d1 / det, d2 / det]
    if not any((p, q, r, s)):
        return "không có" if any(b) else "vô số"
    return "không có" if d1 or d2 else "vô số"
