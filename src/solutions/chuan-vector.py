def do_dai(v):
    return sum(x * x for x in v) ** 0.5  #: Bình phương từng số, cộng lại, lấy căn. Mũ `0.5` là căn bậc hai.

def phan_tich(a, b):
    n = do_dai(a)  #: Tính một lần, dùng lại hai chỗ.
    return n, do_dai([x - y for x, y in zip(a, b)]), [x / n if n else 0.0 for x in a]  #: Lần lượt: độ dài, khoảng cách (độ dài của hiệu), và vector đơn vị. Vector toàn 0 thì không có hướng nên trả về 0, tránh chia cho 0.
