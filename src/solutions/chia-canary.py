import hashlib

def chia(khach, ten, phan_tram):
    if not 0 <= phan_tram <= 100:
        raise ValueError("phần trăm từ 0 tới 100")
    h = int.from_bytes(hashlib.sha256(f"{ten}:{khach}".encode()).digest()[:8], "big")  #: Băm tên khách kèm tên đợt thử. Cùng một khách luôn rơi vào cùng một bên, còn đợt khác thì chia khác.
    return "mới" if h % 10000 < phan_tram * 100 else "cũ"  #: Tăng phần trăm thì khách đang ở bản mới vẫn ở lại bản mới.
