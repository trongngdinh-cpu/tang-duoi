def chieu(a, b):
    k = sum(x * y for x, y in zip(a, b)) / sum(y * y for y in b)  #: Cần bao nhiêu lần b để tới gần a nhất.
    bong = [k * y for y in b]
    return [bong, [x - p for x, p in zip(a, bong)]]  #: Phần còn lại luôn vuông góc với b. Đây là cách tách một vector thành hai phần không dính nhau.
