from contextlib import contextmanager


@contextmanager
def tam_doi(d, **moi):  #: `**moi` gom mọi đối số có tên vào một dict. Gọi `tam_doi(cfg, nhiet=0)` thì `moi` là `{"nhiet": 0}`.
    cu = dict(d)  #: Chép ra dict khác. Viết `cu = d` thì chỉ là thêm nhãn, không giữ được gì.
    d.update(moi)  #: Đổi ngay trên dict của người gọi, vì họ đang cầm chính dict đó.
    try:
        yield d  #: Khối `with` chạy ở đây.
    finally:  #: Có lỗi cũng phải trả lại. Không có `except` nên lỗi vẫn đi lên như đề yêu cầu.
        d.clear()  #: Xóa sạch trước, để key nào vốn không có thì sau khối cũng không có.
        d.update(cu)  #: Đổ lại bản cũ. Không viết `d = cu`, vì như vậy chỉ dời nhãn trong hàm, dict của người gọi vẫn sai.
