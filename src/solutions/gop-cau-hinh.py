def gop(goc, sua):
    ra = dict(goc)
    for k, v in sua.items():
        if isinstance(v, dict) and isinstance(ra.get(k), dict):
            ra[k] = gop(ra[k], v)
        else:
            ra[k] = v
    return ra
