def dinh_thuc(A):
    A = [[float(x) for x in h] for h in A]
    n, det = len(A), 1.0
    for c in range(n):
        tru = max(range(c, n), key=lambda i: abs(A[i][c]))  #: Chọn hàng có số lớn nhất làm trụ, để không chia cho số gần 0.
        if abs(A[tru][c]) < 1e-12:
            return 0.0
        if tru != c:
            A[tru], A[c] = A[c], A[tru]
            det = -det  #: Đổi chỗ hai hàng thì định thức đổi dấu.
        det *= A[c][c]
        for i in range(c + 1, n):
            k = A[i][c] / A[c][c]
            for j in range(c, n):
                A[i][j] -= k * A[c][j]  #: Lấy hàng trừ đi bội của hàng khác không làm đổi định thức. Khử hết xong thì chỉ còn nhân các số trên đường chéo.
    return det
