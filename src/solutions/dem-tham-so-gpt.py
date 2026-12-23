def gpt(V, T, d, L):
    mlp = L * (8 * d * d + 5 * d)  #: MLP nở ra gấp 4 rồi thu lại: hai ma trận `4d²`. Nó chiếm khoảng hai phần ba tham số.
    tong = V * d + T * d + L * (4 * d * d + 4 * d + 4 * d) + mlp + 2 * d  #: Bảng từ vựng, bảng vị trí, attention, các lớp chuẩn hóa, rồi MLP.
    return tong, round(100 * mlp / tong, 1)
