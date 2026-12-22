def cosine(a, b):
    ab = aa = bb = 0.0
    for x, y in zip(a, b, strict=True):
        ab += x * y
        aa += x * x
        bb += y * y
    if aa == 0 or bb == 0:
        return 0.0
    return max(-1.0, min(1.0, ab / (aa * bb) ** 0.5))
