import numpy as np

def truc(ds):
    Q = []
    for v in np.asarray(ds, dtype=float):
        for t in Q:
            v = v - (v @ t) * t  #: Bỏ đi phần đã nằm trên trục cũ. Cái còn lại vuông góc với mọi trục trước đó.
        n = np.linalg.norm(v)
        if n > 1e-9:  #: Còn lại gần như bằng 0 nghĩa là vector này không đem tới hướng mới nào.
            Q.append(v / n)
    return np.array(Q)
