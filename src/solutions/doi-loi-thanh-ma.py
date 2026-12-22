from functools import wraps

def api(bang):
    def trang_tri(f):
        @wraps(f)
        def boc(*args, **kwargs):
            try:
                return 200, f(*args, **kwargs)
            except Exception as e:
                for lop in type(e).__mro__:
                    if lop in bang:
                        return bang[lop], {"loi": str(e)}
                return 500, {"loi": "lỗi máy chủ"}
        return boc
    return trang_tri
