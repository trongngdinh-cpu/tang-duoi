def loai(a, b, c):
    a, b, c = sorted([a, b, c])
    if a + b <= c:
        return "không phải"
    if a == c:
        return "đều"
    if a == b or b == c:
        return "cân"
    return "thường"
