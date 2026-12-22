def sai_chieu(tang, nhap):
    cho = {t: i for i, t in enumerate(tang)}
    muc = lambda f: cho[f.split("/")[0]]
    return sorted((f, g) for f, ds in nhap.items() for g in ds if muc(g) > muc(f))
