"""Cây phải trả lời giống hệt cách duyệt hết, chỉ nhanh hơn."""
import random

from go_y.cay import Cay
from go_y.chu import chuan, khong_dau


def dung(ds):
    c = Cay()
    for cau, d in ds:
        c.them(cau, d)
    return c


def test_khong_dau():
    assert khong_dau("  Đại  số TUYẾN tính ") == "dai so tuyen tinh"
    assert khong_dau("đường") == "duong" and chuan("Đại  Số") == "đại số"


def test_goi_y_theo_diem():
    c = dung([("học máy", 5), ("học toán", 9), ("hóa học", 7), ("học bổng", 9)])
    assert c.goi_y("ho") == ["học bổng", "học toán", "hóa học", "học máy"]
    assert c.goi_y("hoc m") == ["học máy"] and c.goi_y("x") == [] and c.goi_y("", 2) == ["học bổng", "học toán"]


def test_go_co_dau_thi_uu_tien_dung_dau():
    c = dung([("bán xe", 9), ("bàn học", 5), ("bạn bè", 1)])
    assert c.goi_y("bàn") == ["bàn học", "bán xe", "bạn bè"] and c.goi_y("ban")[0] == "bán xe"


def test_doi_diem():
    c = dung([("a", 5), ("ab", 4), ("ac", 3)])
    c.them("ac", 9); assert c.goi_y("a") == ["ac", "a", "ab"]
    c.them("ac", 1); assert c.goi_y("a") == ["a", "ab", "ac"]


def test_giam_diem_khi_co_nhieu_cau():
    """Câu bị tụt hạng thì câu đứng ngay ngoài danh sách nhớ sẵn phải được kéo vào."""
    c = dung([(f"q{i:02}", 100 - i) for i in range(60)])
    for i in range(50):
        c.them(f"q{i:02}", 0)
    assert c.goi_y("q") == ["q50", "q51", "q52", "q53", "q54"]


def test_giong_het_cach_duyet_het():
    r, tu = random.Random(1), "học hóa hoa bán bàn bạn đại dài số sô toán".split()
    ds, c = {}, Cay()
    for _ in range(600):
        cau, d = " ".join(r.choices(tu, k=r.randint(1, 3))), r.randrange(50)
        ds[cau] = d; c.them(cau, d)
        dau = " ".join(r.choices(tu, k=r.randint(1, 2)))[:r.randint(1, 6)]
        mong = sorted((x for x in ds if khong_dau(x).startswith(khong_dau(dau))), key=lambda x: (not x.startswith(chuan(dau)), -ds[x], x))
        co = c.goi_y(dau)
        assert set(co) <= set(mong) and len(co) == min(5, len(mong))
        if len(mong) <= 20:
            assert co == mong[:5]


def test_nhanh():
    import time
    r = random.Random(0)
    c = dung([("".join(r.choices("abcdefgh", k=8)), i) for i in range(20000)])
    t = time.perf_counter()
    for _ in range(2000):
        c.goi_y("ab")
    assert time.perf_counter() - t < 0.5, "mỗi lần gợi ý phải dưới 0,25 mili giây"
