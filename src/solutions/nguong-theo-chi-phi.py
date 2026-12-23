from itertools import groupby

def nguong_re(diem, y, phi_nham, phi_sot):
    phi = phi_sot * sum(y)  #: Bắt đầu bằng cách không báo gì hết: trả tiền cho mọi ca bị sót.
    tot = (float("inf"), phi)
    for t, nhom in groupby(sorted(zip(diem, y), reverse=True), key=lambda c: c[0]):  #: Hạ ngưỡng dần. Các điểm bằng nhau phải vào cùng lúc, vì không ngưỡng nào tách được chúng.
        phi += sum(-phi_sot if l else phi_nham for _, l in nhom)  #: Báo thêm một ca đúng thì bớt tiền sót, báo thêm một ca sai thì tốn tiền báo nhầm.
        if phi < tot[1]:
            tot = (t, phi)
    return tot
