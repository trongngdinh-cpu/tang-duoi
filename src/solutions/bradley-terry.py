import math

def xep_hang(tran, vong=200):
    ten = sorted({t for x in tran for t in x[:2]})
    W = {t: 0.05 * (len(ten) - 1) for t in ten}  #: Cho mỗi cặp một chút trận hòa tưởng tượng, để người toàn thắng không có điểm vô cực.
    N = {(i, j): 0.1 for i in ten for j in ten if i != j}
    for x in tran:
        a, b = x[:2]
        N[a, b] += 1
        N[b, a] += 1
        W[a] += 0.5 if len(x) == 3 else 1
        W[b] += 0.5 if len(x) == 3 else 0
    s = {t: 1.0 for t in ten}
    for _ in range(vong):
        moi = {i: W[i] / sum(N[i, j] / (s[i] + s[j]) for j in ten if j != i) for i in ten}  #: Số trận thắng chia cho số trận đáng lẽ phải thắng với điểm hiện tại. Lặp tới khi đứng yên.
        g = math.exp(sum(math.log(v) for v in moi.values()) / len(ten))
        s = {t: v / g for t, v in moi.items()}
    return [(t, round(1000 + 400 * math.log10(s[t]))) for t in sorted(ten, key=lambda t: (-round(s[t], 9), t))]  #: Đổi sang thang quen thuộc: hơn 400 điểm là khả năng thắng gấp 10 lần.
