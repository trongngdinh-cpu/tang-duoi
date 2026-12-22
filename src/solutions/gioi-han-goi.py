import asyncio


async def chay_gioi_han(viec, k):
    cua = asyncio.Semaphore(k)

    async def boc(v):
        async with cua:
            return await v()
    return await asyncio.gather(*(boc(v) for v in viec))
