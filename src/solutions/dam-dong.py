from math import comb

def da_so(n, p):
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1))  #: Cộng xác suất có hơn một nửa số cây đúng. Con số này chỉ đẹp như vậy khi các cây sai **khác nhau**.
