import copy
from contextlib import contextmanager


@contextmanager
def giao_dich(kho):
    cu = copy.deepcopy(kho)  #: Chép sâu, vì trong kho có thể có list và dict lồng nhau. Chép nông thì ruột vẫn là đồ chung.
    try:
        yield kho  #: Khối `with` chạy ở đúng chỗ này.
    except BaseException:
        kho.clear()  #: Trả ruột cũ về **chính dict đó**, để ai đang cầm `kho` cũng thấy nó đã quay lại.
        kho.update(cu)
        raise  #: Hoàn tác xong vẫn phải báo cho người gọi biết là đã hỏng.
