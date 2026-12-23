"""Gõ sai một chữ vẫn phải ra."""
import random

from go_y.cay import Cay
from go_y.gan_dung import tim


def cay(*ds):
    c = Cay()
    for i, x in enumerate(ds):
        c.them(x, len(ds) - i)
    return c


def test_sai_thieu_thua_mot_chu():
    c = cay("python cơ bản", "pháp luật", "toán cao cấp")
    for go in ("pithon", "pyton", "pythoon", "ptyhon"):
        co = tim(c, go, 2)
        assert co and co[0][1] == "python cơ bản", go
    assert tim(c, "pithon", 1) == [(1, "python cơ bản")] and tim(c, "zzz", 1) == []


def test_dung_thi_khoang_cach_khong():
    c = cay("học máy", "học toán")
    assert tim(c, "hoc", 1) == [(0, "học máy"), (0, "học toán")]


def dai_so(a, b):
    h = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        t, h[0] = h[0], i
        for j, y in enumerate(b, 1):
            t, h[j] = h[j], min(h[j] + 1, h[j - 1] + 1, t + (x != y))
    return h


def test_khop_voi_cach_tinh_cham():
    r = random.Random(3)
    ds = sorted({"".join(r.choices("abc", k=r.randint(2, 7))) for _ in range(60)})
    c = cay(*ds)
    for _ in range(200):
        q = "".join(r.choices("abc", k=r.randint(1, 5)))
        mong = sorted((min(dai_so(q, x)), -c.diem[x], x) for x in ds)  # so với mọi phần đầu của câu
        assert tim(c, q, 1, 5) == [(d, x) for d, _, x in mong if d <= 1][:5], q
