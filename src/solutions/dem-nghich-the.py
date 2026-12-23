def nghich_the(ds):
    def sap(a):
        if len(a) < 2:
            return a, 0
        g = len(a) // 2
        (t, x), (p, y) = sap(a[:g]), sap(a[g:])
        ra, i, j, dem = [], 0, 0, x + y  #: Số cặp ngược trong nửa trái, cộng nửa phải, rồi đếm thêm các cặp nằm vắt qua hai nửa.
        while i < len(t) and j < len(p):
            if t[i] <= p[j]:
                ra.append(t[i])
                i += 1
            else:
                ra.append(p[j])
                j += 1
                dem += len(t) - i  #: Số bên phải được lấy trước thì nó nhỏ hơn **mọi** số còn lại bên trái. Cộng một lượt thay vì đếm từng cặp.
        return ra + t[i:] + p[j:], dem

    return sap(ds)[1]
