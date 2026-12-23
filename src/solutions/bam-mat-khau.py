import hmac
import unicodedata

def bam(mat_khau, muoi, vong):
    p = unicodedata.normalize("NFC", mat_khau).encode()  #: Chữ có dấu gõ trên hai máy có thể khác byte, chuẩn hóa để cùng một mật khẩu luôn ra cùng một chuỗi.
    u = hmac.digest(p, muoi + b"\x00\x00\x00\x01", "sha256")
    kq = int.from_bytes(u, "big")
    for _ in range(vong - 1):  #: Lặp hàng trăm nghìn lần. Người đăng nhập không cảm thấy, người dò hàng tỉ mật khẩu thì có.
        u = hmac.digest(p, u, "sha256")
        kq ^= int.from_bytes(u, "big")
    return f"pbkdf2${vong}${muoi.hex()}${kq.to_bytes(32, 'big').hex()}"  #: Lưu kèm số vòng và muối, để sau này tăng số vòng mà mật khẩu cũ vẫn kiểm được.


def dung(mat_khau, luu):
    try:
        ten, vong, muoi, _ = luu.split("$")
        return ten == "pbkdf2" and hmac.compare_digest(bam(mat_khau, bytes.fromhex(muoi), int(vong)), luu)  #: So bằng `compare_digest` để thời gian không tiết lộ đúng được tới đâu.
    except ValueError:
        return False


def can_bam_lai(luu, vong):
    return int(luu.split("$")[1]) < vong
