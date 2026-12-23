def max_nguoc(a, b, g):
    if a == b:
        return a, g / 2, g / 2  #: Bằng nhau thì không bên nào thắng, chia đôi gradient.
    return (a, g, 0) if a > b else (b, 0, g)  #: Chỉ bên thắng nhận gradient.
