def dao_ham(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)  #: Nhích sang hai bên một khoảng `h`, chia cho **tổng** quãng đường là `2h`.
