from urllib.parse import urlencode


def ghep(goc, tham_so):
    giu = {k: v for k, v in tham_so.items() if v is not None}  #: Bỏ tham số không có giá trị. Dùng `is not None` để số 0 và chuỗi rỗng vẫn được giữ.
    return f"{goc}?{urlencode(giu)}" if giu else goc  #: `urlencode` lo việc đổi dấu cách, dấu `&` và chữ có dấu thành dạng an toàn. Tự nối chuỗi thì sớm muộn cũng sai.
