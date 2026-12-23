def sai_chieu(tang, nhap):
    cho = {t: i for i, t in enumerate(tang)}  #: Tầng đứng trước trong list có số nhỏ hơn. Mũi tên chỉ được đi về phía số nhỏ hoặc cùng tầng.
    muc = lambda f: cho[f.split("/")[0]]
    return sorted((f, g) for f, ds in nhap.items() for g in ds if muc(g) > muc(f))  #: File ở tầng trong mà import tầng ngoài là sai chiều.
