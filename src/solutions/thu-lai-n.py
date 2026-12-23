from functools import wraps


def thu_lai(lan, loai=Exception):  #: Có tham số thì cần ba tầng: tầng này nhận tham số.
    def bao(f):  #: Tầng này nhận hàm cần bọc.
        @wraps(f)  #: `@wraps` chép tên và docstring của hàm gốc sang, để lúc gỡ lỗi không thấy toàn chữ `boc`.
        def boc(*args, **kwargs):
            for i in range(lan):
                try:
                    return f(*args, **kwargs)
                except loai:
                    if i == lan - 1:
                        raise  #: Lần cuối vẫn hỏng thì để lỗi đi ra, đừng nuốt.
        return boc
    return bao
