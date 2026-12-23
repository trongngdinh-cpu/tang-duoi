import hashlib


def bam(noi_dung):
    du_lieu = noi_dung.encode()  #: Đổi ra byte trước, vì đề cần đếm **byte** chứ không đếm ký tự. Chữ `ệ` là 1 ký tự nhưng 3 byte.
    dau = f"blob {len(du_lieu)}\0".encode()  #: Phần đầu theo đúng quy ước của Git. `\0` là byte số 0, dùng làm vách ngăn.
    return hashlib.sha1(dau + du_lieu).hexdigest()  #: Nối hai dãy byte, băm, viết ra 40 ký tự.
