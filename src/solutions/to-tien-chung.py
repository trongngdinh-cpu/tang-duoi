def chung(truoc, a, b):
    def to_tien(c):
        thay, cho = {c}, [c]  #: `thay` tính cả chính commit đó, vì một nhánh có thể là tổ tiên của nhánh kia.
        while cho:
            for cha in truoc[cho.pop()]:
                if cha not in thay:  #: Kiểm trước khi thêm. Hai nhánh gộp rồi lại tách thì một commit có thể tới được bằng nhiều đường.
                    thay.add(cha)
                    cho.append(cha)
        return thay

    ca_hai = to_tien(a) & to_tien(b)
    cha_cua_chung = {cha for c in ca_hai for cha in truoc[c]}  #: Mọi commit là cha của một tổ tiên chung khác.
    con_lai = ca_hai - cha_cua_chung  #: Bỏ chúng đi, còn lại là tổ tiên chung **gần nhất**.
    return con_lai.pop() if con_lai else None
