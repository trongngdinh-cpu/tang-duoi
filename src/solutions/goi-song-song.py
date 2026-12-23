import asyncio
import json

async def chay_het(goi, ham, han=1.0, song_song=3):
    cua, viec = asyncio.Semaphore(song_song), {}

    async def mot(ten, vao):
        if ten not in ham:
            return {"content": f"không có hàm {ten}", "is_error": True}
        async with cua:  #: Semaphore giới hạn số hàm chạy cùng lúc.
            try:
                return {"content": str(await asyncio.wait_for(ham[ten](**vao), han))}
            except TimeoutError:
                return {"content": f"{ten} quá giờ, hạn {han} giây", "is_error": True}  #: Hàm hỏng thì trả lỗi về cho model đọc, không làm sập cả vòng.
            except Exception as e:
                return {"content": f"{type(e).__name__}: {e}", "is_error": True}

    khoa = [(b["name"], json.dumps(b["input"], sort_keys=True)) for b in goi]  #: Cùng hàm, cùng tham số thì chỉ chạy một lần.
    for k, b in zip(khoa, goi):
        if k not in viec:
            viec[k] = asyncio.create_task(mot(b["name"], b["input"]))
    return [{"type": "tool_result", "tool_use_id": b["id"]} | await viec[k] for k, b in zip(khoa, goi)]  #: Trả về đúng thứ tự, và mỗi kết quả phải kèm đúng mã của lời gọi.
