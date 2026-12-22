def nhi_phan(n):
    s = ""
    while n:
        s = str(n % 2) + s
        n //= 2
    return s or "0"
