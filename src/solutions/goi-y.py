def goi_y(tu_dien, go, k):
    khop = [t for t in tu_dien if t.startswith(go)]  #: Cách đơn giản: quét cả từ điển. Trie thay dòng này bằng việc đi thẳng xuống nhánh của phần đã gõ.
    return sorted(khop, key=lambda t: (-tu_dien[t], t))[:k]  #: Từ hay dùng lên trước, bằng nhau thì theo bảng chữ cái.
