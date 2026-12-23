def do(he):
    def p(x):
        if isinstance(x, (int, float)):
            return x
        ps = [p(y) for y in x[-1]]
        can = {"noi": len(ps), "song": 1}.get(x[0], x[1])  #: Nối tiếp thì cần tất cả còn sống, song song thì chỉ cần một, còn lại là cần k trong n.
        d = [1.0]
        for q in ps:
            d = [(d[j] * (1 - q) if j < len(d) else 0) + (d[j - 1] * q if j else 0) for j in range(len(d) + 1)]  #: Tính dần xác suất có đúng j phần còn sống, thêm từng phần một.
        return sum(d[can:])

    a = p(he)
    return round(a, 6), round((1 - a) * 43200, 1)  #: Đổi ra số phút hỏng mỗi tháng cho dễ hình dung: 99.9% là khoảng 43 phút.
