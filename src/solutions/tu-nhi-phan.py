def ve_thap_phan(s):
    n = 0
    for c in s:
        n = 2 * n + (c == "1")  #: Thêm một chữ số vào bên phải là nhân đôi số cũ rồi cộng chữ số mới. `(c == "1")` là `True` hoặc `False`, đem cộng thì thành 1 hoặc 0.
    return n
