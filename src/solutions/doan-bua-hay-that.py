from math import comb

def doan_bua(n, dung, p=0.5):
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(dung, n + 1))  #: Xác suất người đoán bừa đúng được **từng này câu trở lên**. Phải cộng cả các trường hợp tốt hơn, không chỉ đúng con số này.
