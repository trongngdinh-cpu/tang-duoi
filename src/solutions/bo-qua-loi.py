class BoQua:
    def __init__(self, *loai):
        self.loai = loai
        self.loi = None

    def __enter__(self):
        return self

    def __exit__(self, loai, loi, dau_vet):  #: Python gọi hàm này khi ra khỏi khối `with`. Không có lỗi thì cả ba tham số là `None`.
        if isinstance(loi, self.loai):  #: `isinstance(None, ...)` là `False`, nên trường hợp không lỗi tự rơi xuống dưới.
            self.loi = loi
            return True  #: Trả về `True` là nói "tôi lo rồi, đừng ném lỗi ra nữa".
        return False
