def chuyen(tk, khoa, a, b, tien):
    if a == b:  #: Chuyển cho chính mình thì xin cùng một khóa hai lần, tự treo mình.
        return False
    with khoa[min(a, b)], khoa[max(a, b)]:  #: Luôn khóa tài khoản có mã **nhỏ hơn** trước. Hai người chuyển ngược chiều nhau vẫn xin theo cùng thứ tự, nên không thể deadlock.
        if tk[a] < tien:  #: Kiểm tra ở **trong** khóa. Kiểm tra ở ngoài thì tới lúc trừ đã khác rồi.
            return False
        tk[a] -= tien  #: Trừ và cộng cùng nằm trong khóa, không ai thấy được trạng thái giữa chừng.
        tk[b] += tien
        return True
