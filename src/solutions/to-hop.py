def so_buoc(u, w, dich):
    mau = u[0] * w[1] - u[1] * w[0]  #: Bằng 0 nghĩa là hai vector cùng nằm trên một đường thẳng, đi kiểu gì cũng không ra khỏi đường đó.
    if mau == 0:
        return None
    return (dich[0] * w[1] - dich[1] * w[0]) / mau, (u[0] * dich[1] - u[1] * dich[0]) / mau  #: Quy tắc Cramer cho hệ hai phương trình.
