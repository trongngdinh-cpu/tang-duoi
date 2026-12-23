def la_so(x):
    return not isinstance(x, (str, tuple))

def cong(a, b):
    if la_so(a) and la_so(b):
        return a + b
    if a == 0:
        return b
    return a if b == 0 else ("+", a, b)  #: Rút gọn ngay lúc ghép, nếu không công thức sẽ đầy những `0 + x` và `1 * x`.

def nhan(a, b):
    if la_so(a) and la_so(b):
        return a * b
    if a == 0 or b == 0:
        return 0
    if a == 1:
        return b
    return a if b == 1 else ("*", a, b)

def dao_ham(e, bien):
    if not isinstance(e, tuple):
        return 1 if e == bien else 0  #: Tận cùng: chính biến đó thì 1, thứ khác thì 0.
    phep, a, b = e
    da = dao_ham(a, bien)
    if phep == "+":
        return cong(da, dao_ham(b, bien))
    if phep == "*":
        return cong(nhan(da, b), nhan(a, dao_ham(b, bien)))  #: Quy tắc tích, viết ra thành cây công thức mới.
    return nhan(nhan(b, 1 if b == 1 else a if b == 2 else ("**", a, b - 1)), da)  #: Quy tắc lũy thừa, nhân thêm đạo hàm phần bên trong. Đó là chain rule.
