import asyncio
import json

import httpx
import pytest

from tro_ly.api import CauHinh, tao
from tro_ly.kho import Kho, cat
from tro_ly.model import LoiModel, Xong

LAN, NAM = {"Authorization": "Bearer k1"}, {"Authorization": "Bearer k2"}


def dung(goi, **k):
    kho = Kho(); app = tao(CauHinh(khoa={"k1": "lan", "k2": "nam"}, **k), kho, goi, lambda: "2026-12-23")
    return kho, httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://t")


def doc(r): return [json.loads(x[6:]) for x in r.text.split("\n\n") if x]


def model(*chu, vao=100, ra=50):
    nhan = []
    async def goi(he_thong, tin, toi_da):
        nhan.append(tin)
        for c in chu: yield c
        yield Xong("end_turn", vao, ra)
    goi.nhan = nhan; return goi


def test_hoi_dap_va_nho():
    g = model("Bạn nghĩ ", "sao?")
    async def main():
        kho, c = dung(g)
        r = await c.post("/chat", json={"phien": "p1", "cau": "đệ quy là gì"}, headers=LAN)
        assert r.status_code == 200 and doc(r) == [{"chu": "Bạn nghĩ "}, {"chu": "sao?"}, {"xong": "end_turn"}] and "nghĩ" in r.text
        await c.post("/chat", json={"phien": "p1", "cau": "tiếp"}, headers=LAN)
        assert [t["content"] for t in g.nhan[1]] == ["đệ quy là gì", "Bạn nghĩ sao?", "tiếp"]
        assert len((await c.get("/phien/p1", headers=LAN)).json()) == 4 and (await c.get("/phien/p1", headers=NAM)).json() == []
        assert kho.da_chi("lan", "2026-12-23") == pytest.approx(2 * (100 * 1 + 50 * 5) / 1e6) and kho.da_chi("lan", "2026-12-24") == 0
    asyncio.run(main())


def test_chan_o_cua():
    async def main():
        _, c = dung(model("a"))
        assert (await c.post("/chat", json={"phien": "p", "cau": "a"})).status_code == 401
        assert (await c.post("/chat", json={"phien": "../x", "cau": "a"}, headers=LAN)).status_code == 422
        assert (await c.post("/chat", json={"phien": "p", "cau": ""}, headers=LAN)).status_code == 422
        assert (await c.get("/song")).json() == {"ok": True}
    asyncio.run(main())


def test_het_ngan_sach_thi_dung_truoc_khi_goi():
    g = model("a", vao=1000, ra=700)
    async def main():
        _, c = dung(g, tran_ngay=0.01)
        ma = [(await c.post("/chat", json={"phien": "p", "cau": "a"}, headers=LAN)).status_code for _ in range(4)]
        assert ma == [200, 200, 402, 402] and len(g.nhan) == 2 and (await c.post("/chat", json={"phien": "p", "cau": "a"}, headers=NAM)).status_code == 200
    asyncio.run(main())


def test_loi_model_thi_noi_tu_te_va_khong_luu_luot_rong():
    async def goi(*_):
        raise LoiModel(529, "bí mật nội bộ")
        yield
    async def main():
        kho, c = dung(goi); r = await c.post("/chat", json={"phien": "p", "cau": "a"}, headers=LAN)
        assert "quá tải" in doc(r)[0]["loi"] and "bí mật" not in r.text and kho.tin("lan", "p") == [] and kho.da_chi("lan", "2026-12-23") == 0
        assert (await c.post("/chat", json={"phien": "p", "cau": "a"}, headers=LAN)).status_code == 200, "phiên phải được mở khóa sau lỗi"
    asyncio.run(main())


def test_hai_cau_cung_luc_trong_mot_phien():
    async def main():
        cua = asyncio.Event()
        async def goi(*_):
            yield "a"; await cua.wait(); yield Xong("end_turn", 1, 1)
        kho, c = dung(goi); b = {"phien": "p", "cau": "x"}
        mot = asyncio.create_task(c.post("/chat", json=b, headers=LAN)); await asyncio.sleep(0.05)
        assert (await c.post("/chat", json=b, headers=LAN)).status_code == 409
        khac = asyncio.create_task(c.post("/chat", json=b | {"phien": "q"}, headers=LAN)); await asyncio.sleep(0.05); cua.set()
        assert (await mot).status_code == (await khac).status_code == 200
    asyncio.run(main())


def test_khach_bo_di_thi_van_tinh_tien_va_mo_khoa():
    """Gọi thẳng ASGI: nhận hai mẩu rồi ngắt kết nối."""
    async def main():
        async def goi(*_):
            for i in range(1000): yield f"chữ {i} "; await asyncio.sleep(0)
            yield Xong("end_turn", 1, 1)
        kho = Kho(); app = tao(CauHinh(khoa={"k1": "lan"}), kho, goi, lambda: "d"); than = json.dumps({"phien": "p", "cau": "x"}).encode()
        gui, da = [], asyncio.Event()
        async def receive():
            if not gui: gui.append(1); return {"type": "http.request", "body": than}
            await da.wait(); return {"type": "http.disconnect"}
        n = [0]
        async def send(m):
            n[0] += m["type"] == "http.response.body"
            if n[0] >= 2: da.set()
        await asyncio.wait_for(app({"type": "http", "asgi": {"version": "3.0", "spec_version": "2.3"}, "http_version": "1.1", "method": "POST", "path": "/chat", "raw_path": b"/chat", "query_string": b"", "root_path": "", "scheme": "http", "headers": [(b"authorization", b"Bearer k1"), (b"content-type", b"application/json")], "client": ("t", 1), "server": ("t", 80)}, receive, send), 10)
        await asyncio.sleep(0.05); dap = kho.tin("lan", "p")[1]["content"]
        assert dap.startswith("chữ 0 ") and "chữ 999" not in dap and kho.da_chi("lan", "d") > 0
    asyncio.run(main())


def test_cat_lich_su():
    T = lambda v, n: {"role": v, "content": "x" * n}
    ds = [T("user", 100), T("assistant", 100), T("user", 100), T("assistant", 100), T("user", 10)]
    assert cat(ds, 10_000) == ds and cat(ds, 130) == ds[2:] and cat(ds, 70) == ds[4:], "không được bắt đầu bằng lượt của trợ lý"
    assert cat([T("user", 9999)], 10) == [T("user", 9999)], "câu vừa hỏi thì luôn phải giữ"
