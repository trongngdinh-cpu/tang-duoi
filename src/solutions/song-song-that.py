import asyncio
import inspect

async def nhanh(khoi, x, toi_da=3):
    cua = asyncio.Semaphore(toi_da)

    async def mot(f):
        if not inspect.iscoroutinefunction(f):
            return f(x)
        async with cua:
            return await f(x)

    try:
        async with asyncio.TaskGroup() as tg:  #: `TaskGroup`: một nhánh hỏng thì các nhánh khác được hủy, không chạy lang thang.
            viec = {t: tg.create_task(mot(f)) for t, f in khoi.items()}
    except* Exception as eg:
        loi = eg.exceptions[0]  #: Lấy lỗi đầu tiên ra khỏi gói lỗi, để người gọi bắt được như lỗi thường.
    else:
        return {t: v.result() for t, v in viec.items()}
    raise loi
