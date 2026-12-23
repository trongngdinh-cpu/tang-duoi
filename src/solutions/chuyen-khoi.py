def khoi(n, b):
    return [(i, j) for ki in range(0, n, b) for kj in range(0, n, b) for i in range(ki, min(ki + b, n)) for j in range(kj, min(kj + b, n))]  #: Hai vòng ngoài đi qua từng khối, hai vòng trong đi trong khối. `min(..., n)` để khối ở mép không tràn ra ngoài. Đi như vậy thì các ô vừa nạp vào cache được dùng hết rồi mới chuyển chỗ.
