import hmac
import unicodedata

def bam(mat_khau, muoi, vong):
    p = unicodedata.normalize("NFC", mat_khau).encode()
    u = hmac.digest(p, muoi + b"\x00\x00\x00\x01", "sha256")
    kq = int.from_bytes(u, "big")
    for _ in range(vong - 1):
        u = hmac.digest(p, u, "sha256")
        kq ^= int.from_bytes(u, "big")
    return f"pbkdf2${vong}${muoi.hex()}${kq.to_bytes(32, 'big').hex()}"


def dung(mat_khau, luu):
    try:
        ten, vong, muoi, _ = luu.split("$")
        return ten == "pbkdf2" and hmac.compare_digest(bam(mat_khau, bytes.fromhex(muoi), int(vong)), luu)
    except ValueError:
        return False


def can_bam_lai(luu, vong):
    return int(luu.split("$")[1]) < vong
