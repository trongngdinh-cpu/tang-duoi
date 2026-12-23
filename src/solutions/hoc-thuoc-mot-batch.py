import numpy as np

def train(co, X, y, lr=0.1, buoc=300, hat=0):
    r, ra = np.random.default_rng(hat), []
    W = [r.normal(0, (2 / a) ** 0.5, (a, b)) for a, b in zip(co, co[1:])]
    B = [np.zeros(b) for b in co[1:]]
    for _ in range(buoc):
        h = [X]
        for i, (w, b) in enumerate(zip(W, B)):
            z = h[-1] @ w + b
            h.append(np.maximum(z, 0) if i < len(W) - 1 else z)  #: Lớp cuối không qua ReLU, vì đầu ra phải được phép âm.
        e = h[-1] - y
        ra.append(float((e ** 2).mean()))
        G = 2 * e / y.size
        for i in reversed(range(len(W))):
            dW, db = h[i].T @ G, G.sum(axis=0)
            if i:
                G = (G @ W[i].T) * (h[i] > 0)  #: Đi ngược qua trọng số, rồi chặn ở những neuron đang tắt. Phải làm **trước** khi sửa `W`, vì đang cần `W` cũ.
            W[i] -= lr * dW
            B[i] -= lr * db
    return ra
