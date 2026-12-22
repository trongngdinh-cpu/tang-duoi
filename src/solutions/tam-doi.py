from contextlib import contextmanager


@contextmanager
def tam_doi(d, **moi):
    cu = dict(d)
    d.update(moi)
    try:
        yield d
    finally:
        d.clear()
        d.update(cu)
