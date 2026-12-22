import asyncio


async def tai_het(tai, urls):
    kq = await asyncio.gather(*(tai(u) for u in urls), return_exceptions=True)
    return {u: None if isinstance(x, Exception) else x for u, x in zip(urls, kq)}
