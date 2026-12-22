import hashlib


def bam(noi_dung):
    du_lieu = noi_dung.encode()
    dau = f"blob {len(du_lieu)}\0".encode()
    return hashlib.sha1(dau + du_lieu).hexdigest()
