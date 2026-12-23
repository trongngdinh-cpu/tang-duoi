import numpy as np

def xep_dau(chay, h, X, y):
    dung = lambda bat: float((chay(X, bat) == y).mean())
    goc, ra = dung(np.ones(h)), []
    for i in range(h):
        bat = np.ones(h)
        bat[i] = 0  #: Tắt từng đầu một, giữ nguyên các đầu khác.
        ra.append((i, round(goc - dung(bat), 4)))  #: Điểm tụt bao nhiêu thì đầu đó quan trọng bấy nhiêu. Tụt gần 0 nghĩa là cắt đi được.
    return sorted(ra, key=lambda x: (-x[1], x[0]))
