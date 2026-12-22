from itertools import groupby

def nguong_re(diem, y, phi_nham, phi_sot):
    phi = phi_sot * sum(y)
    tot = (float("inf"), phi)
    for t, nhom in groupby(sorted(zip(diem, y), reverse=True), key=lambda c: c[0]):
        phi += sum(-phi_sot if l else phi_nham for _, l in nhom)
        if phi < tot[1]:
            tot = (t, phi)
    return tot
