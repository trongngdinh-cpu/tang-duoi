"""Model giả đi theo kịch bản. Kiểm từng gói tin, vì sai một gói là API thật từ chối."""
import asyncio
import json

from nghien_cuu.agent import chay
from nghien_cuu.cong_cu import CongCu

C = lambda t: {"type": "text", "text": t}
G = lambda i, ten, **d: {"type": "tool_use", "id": i, "name": ten, "input": d}


def model(*kb, token=(10, 5)):
    nhan = []
    async def f(he_thong, tin, mo_ta, ep):
        nhan.append((json.loads(json.dumps(tin)), ep)); k = kb[min(len(nhan), len(kb)) - 1]
        k = k(ep) if callable(k) else k
        return {"content": k, "stop_reason": "tool_use" if any(x["type"] == "tool_use" for x in k) else "end_turn", "usage": {"input_tokens": token[0], "output_tokens": token[1]}}
    f.nhan = nhan; return f


def tim(cum_tu: str, so: int = 3) -> list:
    """Tìm trang."""
    if cum_tu == "hỏng": raise ConnectionError("mất mạng")
    return [cum_tu] * so


async def doc(link: str) -> str:
    """Đọc một trang."""
    await asyncio.sleep(0.05); return "nội dung " + link


CC = [CongCu(tim), CongCu(doc)]


def test_mo_ta_tu_ham():
    assert CC[0].mo_ta == {"name": "tim", "description": "Tìm trang.", "input_schema": {"type": "object", "properties": {"cum_tu": {"type": "string"}, "so": {"type": "integer"}}, "required": ["cum_tu"]}}


def test_mot_luot_day_du():
    m = model([C("Để tôi tìm."), G("t1", "tim", cum_tu="phở", so=1)], [C("Xong.")]); k = asyncio.run(chay("phở?", m, CC))
    assert (k.chu, k.ly_do, k.buoc, k.token, k.goi) == ("Xong.", "xong", 2, 30, [("tim", {"cum_tu": "phở", "so": 1}, False)])
    assert m.nhan[1][0] == [{"role": "user", "content": "phở?"}, {"role": "assistant", "content": [C("Để tôi tìm."), G("t1", "tim", cum_tu="phở", so=1)]}, {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "t1", "content": '["phở"]', "is_error": False}]}]


def test_goi_song_song_van_dung_thu_tu():
    import time
    m = model([G(f"t{i}", "doc", link=f"u{i}") for i in range(6)], [C("ok")]); t = time.perf_counter(); asyncio.run(chay("?", m, CC))
    assert time.perf_counter() - t < 0.2 and [x["tool_use_id"] for x in m.nhan[1][0][-1]["content"]] == [f"t{i}" for i in range(6)]


def test_loi_thi_noi_lai_cho_model():
    m = model([G("1", "tim", cum_tu="hỏng"), G("2", "tim"), G("3", "tim", cum_tu="a", so="ba"), G("4", "xoa_o_dia"), G("5", "tim", cum_tu="a", tu="b")], [C("ok")]); k = asyncio.run(chay("?", m, CC)); r = m.nhan[1][0][-1]["content"]
    assert all(x["is_error"] for x in r) and "mất mạng" in r[0]["content"] and "cum_tu" in r[1]["content"] and "integer" in r[2]["content"] and "xoa_o_dia" in r[3]["content"] and "'tu'" in r[4]["content"] and k.ly_do == "xong"


def test_mac_ket_thi_ep_tra_loi():
    m = model(lambda ep: [C("Tôi biết tới đây.")] if ep else [G("x", "tim", cum_tu="mãi")]); k = asyncio.run(chay("?", m, CC, toi_da_buoc=50))
    assert k.ly_do == "mac ket" and k.buoc == 4 and k.chu == "Tôi biết tới đây."


def test_het_buoc_va_het_token():
    n = [0]
    def moi(ep):
        n[0] += 1; return [C("đành vậy")] if ep else [G(f"t{n[0]}", "tim", cum_tu=f"câu {n[0]}")]
    k = asyncio.run(chay("?", model(moi), CC, toi_da_buoc=5)); assert (k.ly_do, k.buoc, k.chu) == ("het buoc", 5, "đành vậy")
    k = asyncio.run(chay("?", model(moi, token=(900, 100)), CC, toi_da_token=2500)); assert (k.ly_do, k.buoc) == ("het token", 4)


def test_bi_ep_ma_van_doi_goi_ham():
    m = model([C("nói dở "), G("x", "tim", cum_tu="a")]); tin = [{"role": "user", "content": "?"}]; k = asyncio.run(chay("?", m, CC, toi_da_buoc=2, tin=tin))
    assert k.ly_do == "het buoc" and k.chu == "nói dở " and tin[-1]["role"] == "user", "không được để lại tool_use không có kết quả"


def test_luu_vet_roi_chay_tiep():
    vet = []; m = model([G("1", "tim", cum_tu="a")], [G("2", "tim", cum_tu="b")], [C("hết")]); asyncio.run(chay("hỏi", m, CC, ghi=lambda d: vet.append(json.loads(json.dumps(d)))))
    assert [v["buoc"] for v in vet] == [1, 1, 2, 2, 3]
    tin = [{"role": "user", "content": "hỏi"}] + [v["tin"] for v in vet[:2]]; m2 = model([C("xong")]); asyncio.run(chay("hỏi", m2, CC, tin=tin)); assert len(m2.nhan[0][0]) == 3


def test_ket_qua_dai_thi_cat():
    def dai() -> str:
        """x"""
        return "a" * 9000
    s, loi = asyncio.run(CongCu(dai, 100).chay({})); assert not loi and s.startswith("a" * 100) and "8900" in s and len(s) < 160
