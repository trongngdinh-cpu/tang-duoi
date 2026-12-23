def nho(f):
    da = {}  #: Mỗi hàm được bọc có một sổ riêng, vì dòng này chạy lại ở mỗi lần `nho` được gọi.

    def boc(*args):
        if args not in da:  #: `args` là tuple nên làm key được. Đưa list vào thì báo lỗi, `@cache` thật cũng vậy.
            da[args] = f(*args)
        return da[args]
    return boc
