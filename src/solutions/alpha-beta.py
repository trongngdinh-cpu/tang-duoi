def alpha_beta(cay, toi_max):
    def tim(c, toi_max, a, b):
        if not isinstance(c, list):
            return c, 1  #: Một lá: trả về điểm, và tính là đã nhìn một lá.
        tot, la = None, 0
        for x in c:
            d, k = tim(x, not toi_max, a, b)  #: Truyền xuống alpha, beta **mới nhất**, đã được các nhánh bên trái cập nhật.
            la += k
            if toi_max:
                tot = d if tot is None else max(tot, d)
                a = max(a, tot)  #: `a` là biến riêng của lần gọi này. Đổi nó không ảnh hưởng tới nút cha, và đúng là phải như vậy.
            else:
                tot = d if tot is None else min(tot, d)
                b = min(b, tot)
            if a >= b:  #: Một trong hai người đã có lựa chọn không kém ở phía trên. Bằng nhau cũng dừng.
                break
        return tot, la
    return tim(cay, toi_max, float("-inf"), float("inf"))
