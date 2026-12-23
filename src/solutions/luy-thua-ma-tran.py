M = 10**9 + 7

def nhan(A, B):
    return [[sum(x * y for x, y in zip(h, c)) % M for c in zip(*B)] for h in A]

def luy_thua(A, n):
    ra = [[int(i == j) for j in range(len(A))] for i in range(len(A))]  #: Ma trận đơn vị, đóng vai số 1 trong phép nhân.
    while n:
        if n % 2:  #: n lẻ thì nhân thêm một lần cho kết quả.
            ra = nhan(ra, A)
        A = nhan(A, A)  #: Bình phương lên: A, A², A⁴... Mũ một tỉ chỉ cần khoảng 30 lần.
        n //= 2
    return ra
