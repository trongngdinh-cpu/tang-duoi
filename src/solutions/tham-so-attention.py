def dem(d, h, T, hk=None):
    hk = hk or h
    return 2 * d * d + 2 * d * (hk * d // h), h * T * T  #: Q và ma trận ra luôn là `d × d`. K và V nhỏ đi khi nhiều đầu dùng chung. Số ô điểm tăng theo **bình phương** độ dài câu.
