from math import log

def sprt(chay, tot, xau, alpha=0.05, beta=0.05, toi_da=500):
    if not 0 < xau < tot < 1:
        raise ValueError("cần 0 < xau < tot < 1")
    dung, hong = log(tot / xau), log((1 - tot) / (1 - xau))  #: Mỗi lần đạt cộng thêm một chút bằng chứng, mỗi lần hỏng trừ đi một chút.
    tren, duoi = log((1 - beta) / alpha), log(beta / (1 - alpha))
    kim = c = 0
    for n in range(1, toi_da + 1):
        ok = bool(chay())
        c += ok
        kim += dung if ok else hong
        if kim >= tren:  #: Bằng chứng vượt một trong hai vạch thì dừng luôn. Agent rất tốt hoặc rất tệ sẽ được kết luận chỉ sau vài lần chạy.
            return "tốt", n, c
        if kim <= duoi:
            return "xấu", n, c
    return "chưa rõ", toi_da, c
