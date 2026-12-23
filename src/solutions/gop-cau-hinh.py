def gop(goc, sua):
    ra = dict(goc)  #: Chép ra trước khi sửa, để cấu hình gốc không bị đụng tới.
    for k, v in sua.items():
        if isinstance(v, dict) and isinstance(ra.get(k), dict):  #: Chỉ khi **cả hai bên** đều là dict thì mới gộp sâu. Một bên là số, một bên là dict thì bên mới thắng.
            ra[k] = gop(ra[k], v)
        else:
            ra[k] = v
    return ra
