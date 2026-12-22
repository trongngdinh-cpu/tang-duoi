def chung(truoc, a, b):
    def to_tien(c):
        thay, cho = {c}, [c]
        while cho:
            for cha in truoc[cho.pop()]:
                if cha not in thay:
                    thay.add(cha)
                    cho.append(cha)
        return thay

    ca_hai = to_tien(a) & to_tien(b)
    cha_cua_chung = {cha for c in ca_hai for cha in truoc[c]}
    con_lai = ca_hai - cha_cua_chung
    return con_lai.pop() if con_lai else None
