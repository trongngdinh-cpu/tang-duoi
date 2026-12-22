"""Phần lõi: không mạng, không file. Chạy xong trong chưa tới một giây."""
import pytest

from ban_tin.loi import Bai, diem_nong, gop, loc, ra_markdown, tu_json, xep_hang

GIO = 3600


def bai(id=1, tieu_de="Python 3.15", diem=100, luc=0, link="https://a.vn"):
    return Bai(id=id, tieu_de=tieu_de, link=link, diem=diem, luc=luc)


def test_tu_json_lay_dung_truong():
    d = {"id": 7, "type": "story", "title": " LLM mới ", "url": "https://x.vn", "score": 50, "time": 1000, "by": "an"}
    assert tu_json(d) == Bai(id=7, tieu_de="LLM mới", link="https://x.vn", diem=50, luc=1000)


def test_tu_json_khong_co_url_thi_dung_trang_thao_luan():
    b = tu_json({"id": 7, "type": "story", "title": "Hỏi", "score": 1, "time": 5})
    assert b.link == "https://news.ycombinator.com/item?id=7"


@pytest.mark.parametrize("d", [
    None,
    {},
    {"id": 1, "type": "comment", "text": "hay"},
    {"id": 1, "type": "story", "title": "bị xóa", "deleted": True, "time": 1},
    {"id": 1, "type": "story", "title": "chết", "dead": True, "time": 1},
    {"id": 1, "type": "story", "title": "   ", "time": 1},
])
def test_tu_json_bo_qua_thu_khong_phai_bai_viet(d):
    assert tu_json(d) is None


def test_loc_theo_tu_khoa_khong_phan_biet_hoa_thuong():
    ds = [bai(1, "New LLM released"), bai(2, "Cooking rice"), bai(3, "llm agents in Rust")]
    assert [b.id for b in loc(ds, ["LLM"])] == [1, 3]


def test_loc_khop_ca_tu_chu_khong_khop_mot_khuc():
    ds = [bai(1, "AI beats chess"), bai(2, "He said maintain it"), bai(3, "Open-source AI: a guide")]
    assert [b.id for b in loc(ds, ["ai"])] == [1, 3]


def test_loc_khong_co_tu_khoa_thi_giu_het_va_van_xet_diem():
    ds = [bai(1, diem=5), bai(2, diem=50)]
    assert [b.id for b in loc(ds, [], diem_toi_thieu=10)] == [2]


def test_diem_nong_giam_theo_thoi_gian():
    moi, cu = diem_nong(bai(diem=100, luc=0), GIO), diem_nong(bai(diem=100, luc=0), 24 * GIO)
    assert moi > cu > 0


def test_diem_nong_khong_loi_khi_bai_vua_dang():
    assert diem_nong(bai(diem=10, luc=100), 100) > 0


def test_xep_hang_nong_truoc_va_on_dinh_khi_bang_nhau():
    ds = [bai(3, diem=10), bai(1, diem=10), bai(2, diem=99)]
    assert [b.id for b in xep_hang(ds, GIO)] == [2, 1, 3]


def test_gop_bo_trung_va_giu_diem_cao_hon():
    cu, moi = [bai(1, diem=10), bai(2, diem=70)], [bai(1, diem=30), bai(2, diem=5), bai(3)]
    ra = gop(cu, moi)
    assert {b.id: b.diem for b in ra} == {1: 30, 2: 70, 3: 100}
    assert [b.diem for b in cu] == [10, 70], "không được sửa list đưa vào"


def test_ra_markdown():
    chu = ra_markdown([bai(1, "A [mới]", diem=12, link="https://a.vn/x")], "2026-12-23")
    assert chu.startswith("# Bản tin 2026-12-23\n")
    assert "1. [A \\[mới\\]](https://a.vn/x), 12 điểm" in chu


def test_ra_markdown_khong_co_tin():
    assert "Hôm nay không có tin nào" in ra_markdown([], "2026-12-23")
