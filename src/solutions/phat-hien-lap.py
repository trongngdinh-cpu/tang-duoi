def lap(hanh_dong, lan=3):
    for d in range(1, len(hanh_dong) // lan + 1):
        duoi = hanh_dong[-d * lan:]
        if all(x == duoi[i % d] for i, x in enumerate(duoi)):
            return duoi[:d]
    return None
