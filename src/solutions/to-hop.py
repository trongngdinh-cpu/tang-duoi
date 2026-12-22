def so_buoc(u, w, dich):
    mau = u[0] * w[1] - u[1] * w[0]
    if mau == 0:
        return None
    return (dich[0] * w[1] - dich[1] * w[0]) / mau, (u[0] * dich[1] - u[1] * dich[0]) / mau
