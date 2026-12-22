import asyncio

async def chay_gioi_han(viec, n):
    ra, chong = [None] * len(viec), enumerate(viec)

    async def nguoi_lam():
        for i, f in chong:
            ra[i] = await f()

    await asyncio.gather(*(nguoi_lam() for _ in range(n)))
    return ra
