def chon(index, bang, khoang):
    def dung(cot):
        n = 0
        for c in cot:
            if c in bang:  #: Index như danh bạ xếp theo họ rồi tới tên: chỉ dùng được các cột **liền nhau từ trái sang**.
                n += 1
            else:
                return n + (c == khoang)  #: Gặp cột so khoảng thì dùng được nó rồi dừng, các cột sau không còn theo thứ tự nữa.
        return n

    ung = [t for t in index if dung(index[t])]
    return min(ung, key=lambda t: (-dung(index[t]), len(index[t]), t), default=None)  #: Dùng được nhiều cột nhất thì thắng, bằng nhau thì lấy index gọn hơn.
