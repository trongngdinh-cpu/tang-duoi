import base64
import hashlib
import hmac
import json

class TuChoi(Exception):
    def __init__(self, ly_do):
        super().__init__(ly_do)
        self.ly_do = ly_do


def ma(b):
    return base64.urlsafe_b64encode(b).decode().rstrip("=")  #: Kiểu base64 dùng được trong URL, bỏ dấu `=`.


def giai(s):
    return base64.b64decode(s.encode("ascii") + b"=" * (-len(s) % 4), altchars=b"-_", validate=True)  #: Bù lại dấu `=`, và `validate=True` để ký tự lạ bị từ chối thay vì bị bỏ qua.


def ky(than, khoa, ma_khoa):
    dau = {"alg": "HS256", "typ": "JWT", "kid": ma_khoa}
    d, t = (ma(json.dumps(x, separators=(",", ":"), ensure_ascii=False).encode()) for x in (dau, than))
    return f"{d}.{t}.{ma(hmac.new(khoa, f'{d}.{t}'.encode(), hashlib.sha256).digest())}"  #: Ký lên **cả** phần đầu lẫn phần thân.


def soat(token, khoa, bay_gio, noi_nhan, lech=30):
    phan = token.split(".")
    if len(phan) != 3:  #: Sai dạng thì từ chối ngay.
        raise TuChoi("dạng")
    try:
        dau, than = json.loads(giai(phan[0])), json.loads(giai(phan[1]))
    except ValueError:
        raise TuChoi("dạng") from None
    if not isinstance(dau, dict) or not isinstance(than, dict):
        raise TuChoi("dạng")
    if dau.get("alg") != "HS256":  #: Chỉ chấp nhận đúng một thuật toán do **mình** định. Tin vào `alg` trong token là lỗ hổng kinh điển: kẻ tấn công ghi `none`.
        raise TuChoi("thuật toán")
    k = khoa.get(dau.get("kid"))  #: Tìm khóa theo mã, để đổi khóa mà token cũ vẫn soát được.
    if k is None:
        raise TuChoi("khóa lạ")
    try:
        chu_ky = giai(phan[2])
    except ValueError:
        chu_ky = b""
    if not hmac.compare_digest(chu_ky, hmac.new(k, f"{phan[0]}.{phan[1]}".encode(), hashlib.sha256).digest()):  #: So chữ ký bằng hàm có thời gian cố định, để không lộ sai ở ký tự thứ mấy.
        raise TuChoi("chữ ký")
    so = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    if not so(than.get("exp")) or bay_gio >= than["exp"] + lech:  #: Không có hạn cũng là từ chối. Cho lệch vài giây vì đồng hồ các máy không khớp hẳn.
        raise TuChoi("hết hạn")
    if "nbf" in than and (not so(than["nbf"]) or bay_gio < than["nbf"] - lech):
        raise TuChoi("chưa tới lúc")
    aud = than.get("aud", [])
    if noi_nhan not in ([aud] if isinstance(aud, str) else aud):  #: Token phát cho dịch vụ khác thì không dùng được ở đây.
        raise TuChoi("nơi nhận")
    return than
