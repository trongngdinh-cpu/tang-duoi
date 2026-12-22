"""Phần mạng, nhưng không gọi mạng thật: đưa vào một hàm lấy dữ liệu giả."""
import asyncio

import pytest

from ban_tin.mang import LoiTam, lay_top, thu_lai


def may_chu(so_bai=20, cham=0.0, hong=()):
    ghi = {"dang": 0, "cao_nhat": 0, "goi": 0}

    async def lay(duong):
        ghi["goi"] += 1
        if duong == "topstories.json":
            return list(range(1, so_bai + 1))
        ghi["dang"] += 1
        ghi["cao_nhat"] = max(ghi["cao_nhat"], ghi["dang"])
        try:
            await asyncio.sleep(cham)
        finally:
            ghi["dang"] -= 1
        i = int(duong.removeprefix("item/").removesuffix(".json"))
        if i in hong:
            raise LoiTam("503")
        return {"id": i, "type": "story", "title": f"Bài {i}", "score": i, "time": i}

    return lay, ghi


async def khong_ngu(_):
    pass


def test_lay_dung_n_bai_va_giu_thu_tu():
    lay, _ = may_chu()
    ra = asyncio.run(lay_top(lay, 5, ngu=khong_ngu))
    assert [b.id for b in ra] == [1, 2, 3, 4, 5]


def test_khong_qua_so_viec_cung_luc():
    lay, ghi = may_chu(cham=0.01)
    asyncio.run(lay_top(lay, 12, cung_luc=4, ngu=khong_ngu))
    assert ghi["cao_nhat"] == 4


def test_mot_bai_hong_thi_cac_bai_khac_van_co():
    lay, _ = may_chu(hong={2})
    ra = asyncio.run(lay_top(lay, 4, ngu=khong_ngu))
    assert [b.id for b in ra] == [1, 3, 4]


def test_thu_lai_cho_tang_dan_roi_thanh_cong():
    cho, lan = [], []

    async def ngu(s):
        cho.append(s)

    async def viec():
        lan.append(1)
        if len(lan) < 3:
            raise LoiTam("429")
        return "ok"

    assert asyncio.run(thu_lai(viec, lan=4, ngu=ngu)) == "ok"
    assert cho == [1, 2]


def test_thu_lai_het_luot_thi_loi_di_len():
    async def viec():
        raise LoiTam("503")

    with pytest.raises(LoiTam):
        asyncio.run(thu_lai(viec, lan=2, ngu=khong_ngu))


def test_loi_khac_thi_khong_thu_lai():
    lan = []

    async def viec():
        lan.append(1)
        raise ValueError("sai dữ liệu")

    with pytest.raises(ValueError):
        asyncio.run(thu_lai(viec, lan=5, ngu=khong_ngu))
    assert len(lan) == 1
