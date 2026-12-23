"""Máy chủ model giả, nói đúng giao thức SSE, kể cả lúc hỏng."""
import asyncio
import json

import httpx
import pytest

from tro_ly.model import LoiModel, Xong, goi

SK = lambda **d: f"event: {d['type']}\ndata: {json.dumps(d, ensure_ascii=False)}\n\n"
DAU = SK(type="message_start", message={"usage": {"input_tokens": 12, "output_tokens": 1}})
CHU = lambda c: SK(type="content_block_delta", index=0, delta={"type": "text_delta", "text": c})
CUOI = lambda ly_do="end_turn", ra=7: SK(type="message_delta", delta={"stop_reason": ly_do}, usage={"output_tokens": ra}) + SK(type="message_stop")


def chay(*kich_ban, cat=9):
    """Mỗi phần tử kịch bản là (mã, thân). Thân được gửi từng mẩu `cat` byte để thử chỗ cắt giữa chữ có dấu."""
    nhan, ngu, kb = [], [], list(kich_ban)

    async def than(b):
        for i in range(0, len(b), cat):
            yield b[i:i + cat]

    def may(req):
        nhan.append(json.loads(req.content)); ma, t = kb.pop(0)
        if ma == 0:
            raise httpx.ConnectError("mất mạng")
        return httpx.Response(ma, content=than(t.encode()))

    async def nghi(s): ngu.append(s)

    async def main():
        ra = []
        async with httpx.AsyncClient(transport=httpx.MockTransport(may), base_url="http://m") as c:
            try:
                async for x in goi(c, "m1", "hệ thống", [{"role": "user", "content": "hỏi"}], ngu=nghi): ra.append(x)
            except LoiModel as e: ra.append(e)
        return ra
    return asyncio.run(main()), nhan, ngu


@pytest.mark.parametrize("cat", [1, 3, 9, 5000])
def test_stream(cat):
    ra, nhan, _ = chay((200, DAU + SK(type="ping") + CHU("Chào ") + CHU("bạn nhé") + CUOI()), cat=cat)
    assert ra == ["Chào ", "bạn nhé", Xong("end_turn", 12, 7)]
    assert nhan[0]["stream"] is True and nhan[0]["system"] == "hệ thống" and nhan[0]["messages"] == [{"role": "user", "content": "hỏi"}]


def test_qua_tai_thi_cho_roi_thu_lai():
    ra, nhan, ngu = chay((429, "{}"), (0, ""), (200, DAU + CHU("a") + CUOI()))
    assert ra[0] == "a" and len(nhan) == 3 and ngu == [1, 2]


def test_loi_cua_minh_thi_khong_thu_lai():
    ra, nhan, _ = chay((400, "sai rồi")); assert isinstance(ra[0], LoiModel) and ra[0].ma == 400 and len(nhan) == 1
    ra, nhan, _ = chay((529, ""), (529, ""), (529, "")); assert ra[0].ma == 529 and len(nhan) == 3


def test_dut_giua_chung_thi_khong_noi_lai_tu_dau():
    """Đã phát chữ ra màn hình rồi mà thử lại thì người dùng thấy câu bị lặp."""
    qua_tai = SK(type="error", error={"type": "overloaded_error", "message": "x"})
    for hong in (DAU + CHU("Một nửa"), DAU + CHU("Một nửa") + qua_tai):
        ra, nhan, _ = chay((200, hong)); assert ra[0] == "Một nửa" and isinstance(ra[1], LoiModel) and len(nhan) == 1
    ra, nhan, _ = chay((200, DAU + qua_tai), (200, DAU + CHU("ổn") + CUOI())); assert ra[0] == "ổn" and len(nhan) == 2
