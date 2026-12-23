def giai(A, b):
    (p, q), (r, s) = A
    det = p * s - q * r  #: Định thức khác 0 thì phép biến đổi làm ngược lại được.
    d1, d2 = b[0] * s - q * b[1], p * b[1] - b[0] * r
    if det:
        return [d1 / det, d2 / det]
    if not any((p, q, r, s)):  #: Ma trận toàn 0 nuốt mọi thứ về gốc. Đích khác gốc thì không tới được.
        return "không có" if any(b) else "vô số"
    return "không có" if d1 or d2 else "vô số"  #: Mặt phẳng bị ép thành một đường. Đích nằm ngoài đường đó thì vô nghiệm, nằm trên thì có vô số cách.
