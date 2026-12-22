import copy
from contextlib import contextmanager


@contextmanager
def giao_dich(kho):
    cu = copy.deepcopy(kho)
    try:
        yield kho
    except BaseException:
        kho.clear()
        kho.update(cu)
        raise
