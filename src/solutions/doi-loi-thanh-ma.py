from functools import wraps

def api(bang):
    def trang_tri(f):
        @wraps(f)
        def boc(*args, **kwargs):
            try:
                return 200, f(*args, **kwargs)
            except Exception as e:
                for lop in type(e).__mro__:  #: `__mro__` là lớp của lỗi rồi tới các lớp cha. Đi lần lượt nên khớp được cái **gần nhất**, kể cả khi bảng chỉ có lớp cha.
                    if lop in bang:
                        return bang[lop], {"loi": str(e)}
                return 500, {"loi": "lỗi máy chủ"}  #: Lỗi lạ thì không đưa nội dung ra ngoài, vì trong đó có thể có đường dẫn hay câu SQL.
        return boc
    return trang_tri
