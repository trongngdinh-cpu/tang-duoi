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
        async with asyncio.TaskGroup() as tg:
            viec = {t: tg.create_task(mot(f)) for t, f in khoi.items()}
    except* Exception as eg:
        loi = eg.exceptions[0]
    else:
        return {t: v.result() for t, v in viec.items()}
    raise loi
