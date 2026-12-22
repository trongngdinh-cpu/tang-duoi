def xep_tang(du_lieu, tang):
    con = [suc for _, suc, _ in tang]
    cho, tong = {}, 0
    for ten in sorted(du_lieu, key=lambda t: (-du_lieu[t][1] / du_lieu[t][0], t)):
        co, doc = du_lieu[ten]
        for i, (ten_tang, _, tg) in enumerate(tang):
            if con[i] >= co:
                con[i] -= co
                cho[ten] = ten_tang
                tong += doc * tg
                break
        else:
            raise ValueError(f"không đủ chỗ cho {ten}")
    return cho, tong
