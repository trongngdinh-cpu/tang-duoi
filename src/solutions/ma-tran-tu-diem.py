def tim_ma_tran(truoc, sau):
    (a, c), (b, d) = truoc  #: Hai điểm ban đầu, xếp thành hai **cột** của một ma trận.
    det = a * d - b * c  #: Định thức. Bằng 0 nghĩa là hai điểm nằm trên cùng một đường thẳng qua gốc, không đủ thông tin.
    if det == 0:
        return None
    nguoc = [[d / det, -b / det], [-c / det, a / det]]  #: Công thức nghịch đảo của ma trận 2×2: đổi chỗ đường chéo chính, đổi dấu đường chéo phụ, chia cho định thức.
    (s0, s2), (s1, s3) = sau
    S = [[s0, s1], [s2, s3]]  #: Hai điểm sau biến đổi, cũng xếp thành cột.
    return [[sum(S[i][k] * nguoc[k][j] for k in range(2)) for j in range(2)] for i in range(2)]  #: Từ $M \cdot \text{trước} = \text{sau}$ suy ra $M = \text{sau} \cdot \text{trước}^{-1}$. Dòng này là phép nhân ma trận viết tay.
