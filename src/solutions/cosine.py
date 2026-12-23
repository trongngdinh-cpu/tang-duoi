def cosine(a, b):
    ab = aa = bb = 0.0  #: Ba tổng cần tính: a·b, a·a, b·b.
    for x, y in zip(a, b, strict=True):  #: Gom cả ba trong một vòng. `strict=True` báo lỗi nếu hai vector dài khác nhau, thay vì lặng lẽ bỏ phần thừa.
        ab += x * y
        aa += x * x
        bb += y * y
    if aa == 0 or bb == 0:  #: Vector 0 không có hướng.
        return 0.0
    return max(-1.0, min(1.0, ab / (aa * bb) ** 0.5))  #: Tích hai độ dài bằng căn của tích hai tổng bình phương. Sai số làm tròn có thể ra 1.0000000002, nên kẹp lại trong khoảng -1 tới 1.
