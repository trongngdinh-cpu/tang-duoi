import random

def train(So, X, y, an=8, lr=0.1, buoc=100, hat=0):
    r, vao = random.Random(hat), len(X[0])
    W1 = [[So(r.gauss(0, 1)) for _ in range(vao)] for _ in range(an)]
    b1 = [So(0.0) for _ in range(an)]
    w2, b2 = [So(r.gauss(0, 0.5)) for _ in range(an)], So(0.0)
    tham_so = [p for h in W1 for p in h] + b1 + w2 + [b2]

    def du_doan(x):
        h = [(sum(w * v for w, v in zip(ws, x)) + b).relu() for ws, b in zip(W1, b1)]
        return sum(w * v for w, v in zip(w2, h)) + b2

    ra = []
    for _ in range(buoc):
        loss = sum((du_doan(x) - t) ** 2 for x, t in zip(X, y)) * (1 / len(X))  #: Tính loss cũng chính là lúc đồ thị được ghi lại.
        for p in tham_so:
            p.g = 0.0  #: Xóa gradient cũ, vì `backward` cộng dồn vào `g`.
        loss.backward()
        for p in tham_so:
            p.v -= lr * p.g  #: Một bước gradient descent cho từng số.
        ra.append(float(loss.v))
    return ra, lambda x: du_doan(x).v
