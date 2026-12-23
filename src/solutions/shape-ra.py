def rong(a, b):
    n = max(len(a), len(b))
    a, b = (1,) * (n - len(a)) + tuple(a), (1,) * (n - len(b)) + tuple(b)  #: Thêm số 1 vào bên trái cho hai shape dài bằng nhau.
    if any(x != y and 1 not in (x, y) for x, y in zip(a, b)):  #: Mỗi trục phải bằng nhau, hoặc một bên là 1.
        return None
    return tuple(y if x == 1 else x for x, y in zip(a, b))

def shape_ra(phep, *shapes):
    a, b = shapes[:2]
    if phep == "cong":
        return rong(a, b)
    if phep == "cat":
        d = shapes[2]
        if len(a) != len(b) or any(x != y for i, (x, y) in enumerate(zip(a, b)) if i != d):
            return None
        return a[:d] + (a[d] + b[d],) + a[d + 1:]
    truoc = rong(a[:-2], b[:-2])
    return None if a[-1] != b[-2] or truoc is None else truoc + (a[-2], b[-1])  #: Phép nhân ma trận chỉ dùng hai trục cuối, các trục trước đó broadcasting như phép cộng.
