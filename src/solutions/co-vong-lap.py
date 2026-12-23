def co_vong(g):
    dang, xong = set(), set()  #: Xám và đen. Không nằm trong tập nào thì là trắng.

    def tham(u):
        if u in xong:  #: Đã kiểm rồi, không có vòng qua đây.
            return False
        if u in dang:  #: Quay về một đỉnh đang trên đường: có vòng.
            return True
        dang.add(u)  #: Bước vào.
        if any(tham(v) for v in g.get(u, [])):  #: Hỏi từng hàng xóm, gặp một cái có vòng là dừng. `g.get(u, [])` phòng đỉnh không có mục riêng.
            return True
        dang.remove(u)  #: Rời khỏi đường.
        xong.add(u)
        return False

    return any(tham(u) for u in g)  #: Bắt đầu từ mọi đỉnh.
