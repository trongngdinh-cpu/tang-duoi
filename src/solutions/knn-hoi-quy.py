import math

def doan_gia(X, y, q, k):
    gan = sorted(((math.dist(x, q), v) for x, v in zip(X, y)), key=lambda p: p[0])[:k]
    trung = [v for d, v in gan if d == 0]  #: Trùng khớp hoàn toàn thì khoảng cách bằng 0, không chia được, nên xử lý riêng.
    if trung:
        return sum(trung) / len(trung)
    return sum(v / d for d, v in gan) / sum(1 / d for d, _ in gan)  #: Hàng xóm càng gần thì tiếng nói càng lớn.
