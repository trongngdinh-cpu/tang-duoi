M = 10**9 + 7

def nhan(A, B):
    return [[sum(x * y for x, y in zip(h, c)) % M for c in zip(*B)] for h in A]

def luy_thua(A, n):
    ra = [[int(i == j) for j in range(len(A))] for i in range(len(A))]
    while n:
        if n % 2:
            ra = nhan(ra, A)
        A = nhan(A, A)
        n //= 2
    return ra
