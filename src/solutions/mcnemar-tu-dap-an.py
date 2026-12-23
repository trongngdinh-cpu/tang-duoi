from math import comb

def so_sanh(that, a, b):
    kq = [(t == x, t == y) for t, x, y in zip(that, a, b, strict=True)]
    m = len(kq)
    chi_a, chi_b = kq.count((True, False)), kq.count((False, True))  #: Chỉ những câu mà một bên đúng một bên sai mới nói lên điều gì. Cả hai cùng đúng thì không phân biệt được ai hơn.
    n = chi_a + chi_b
    p = min(1.0, 2 * sum(comb(n, i) for i in range(min(chi_a, chi_b) + 1)) / 2 ** n)  #: Nếu hai mô hình ngang nhau thì các câu đó chia như tung đồng xu.
    return {"a": sum(x for x, _ in kq) / m, "b": sum(y for _, y in kq) / m, "chi_a": chi_a, "chi_b": chi_b, "p": p}
