def gan_bang(a, b):
    return abs(a - b) <= 1e-9 * max(abs(a), abs(b))  #: Ngưỡng co giãn theo độ lớn của số: hai số cỡ tỉ được lệch nhiều hơn hai số cỡ 1. Dùng `<=` để `0.0` với `0.0` vẫn ra đúng, vì khi đó cả hai vế bằng 0.
