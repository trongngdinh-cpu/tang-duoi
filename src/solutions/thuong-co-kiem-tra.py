import numpy as np

def reinforce(z, dung, buoc, lr, lo, r):
    z, K, tb = z.astype(float).copy(), len(z), []
    for _ in range(buoc):
        p = np.exp(z - z.max())
        p /= p.sum()
        ids = r.choice(K, lo, p=p)  #: Thử nhiều câu trả lời theo xác suất hiện tại.
        t = np.array([float(dung(i)) for i in ids])
        tb.append(float(t.mean()))
        z += lr * ((t - t.mean())[:, None] * (np.eye(K)[ids] - p)).mean(axis=0)  #: Câu nào tốt hơn **trung bình của lô** thì đẩy xác suất lên, kém hơn thì hạ xuống. Trừ trung bình giúp bớt dao động.
    return z, tb
