from urllib.parse import urlencode


def ghep(goc, tham_so):
    giu = {k: v for k, v in tham_so.items() if v is not None}
    return f"{goc}?{urlencode(giu)}" if giu else goc
