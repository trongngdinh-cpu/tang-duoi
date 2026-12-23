from math import comb

def duong_di(L, g):
    phan = [comb(L, k) * g ** k for k in range(L + 1)]  #: Mỗi khối có thể đi qua hoặc đi tắt. Có `comb(L, k)` đường qua đúng `k` khối, và mỗi khối làm gradient còn `g` lần.
    return 2 ** L, L / 2, round(sum(phan[:L // 2 + 1]) / sum(phan), 4)  #: Gần như toàn bộ gradient đi theo các đường **ngắn**. Vì vậy mạng 100 lớp vẫn train được.
