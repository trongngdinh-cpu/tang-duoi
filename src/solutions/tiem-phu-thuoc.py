import inspect

class Can:
    def __init__(self, g):
        self.g = g


def goi(f, thay=None, **san):
    nho, dang, mo, thay = {}, set(), [], thay or {}

    def doi_so(h, bo=()):
        return {p.name: giai(p.default.g) for p in inspect.signature(h).parameters.values() if isinstance(p.default, Can) and p.name not in bo}  #: Đọc khai báo của hàm để biết nó cần gì, thay vì để hàm tự đi tạo.

    def giai(g):
        if g in nho:  #: Cùng một thứ thì mỗi yêu cầu chỉ tạo một lần.
            return nho[g]
        if g in dang:
            raise RuntimeError(f"phụ thuộc vòng tròn ở {g.__name__}")
        dang.add(g)
        that = thay.get(g, g)  #: Lúc test thì thay database thật bằng đồ giả ở đúng chỗ này, không sửa hàm nào.
        v = that(**doi_so(that))
        if inspect.isgenerator(v):  #: Hàm có `yield`: phần trước là mở, phần sau là đóng.
            gen, v = v, next(v)
            mo.append(gen)
        nho[g] = v
        dang.discard(g)
        return v

    dang.add(f)
    loi = None
    try:
        return f(**doi_so(f, san), **san)
    except BaseException as e:
        loi = e
        raise
    finally:
        for gen in reversed(mo):  #: Đóng theo thứ tự ngược lại lúc mở.
            if loi is None:
                next(gen, None)
            else:
                try:
                    gen.throw(loi)
                except StopIteration:
                    pass
                except BaseException as e:
                    if e is not loi:
                        raise
