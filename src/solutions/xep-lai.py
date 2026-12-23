import asyncio

async def xep_lai(hoi, uv, cham, k=5, lo=16, han=1.0, san=None):
    if not uv:
        return [], "ok"
    viec = {asyncio.create_task(cham(hoi, uv[i:i + lo])): i for i in range(0, len(uv), lo)}
    xong, dang = await asyncio.wait(viec, timeout=han)
    for t in dang:
        t.cancel()
    if dang:
        await asyncio.gather(*dang, return_exceptions=True)
    diem = {}
    for t in xong:
        if t.exception() is None:
            diem.update(enumerate(t.result(), viec[t]))
    tt = "ok" if len(diem) == len(uv) else "mot phan" if diem else "du phong"
    co = sorted((i for i in diem if san is None or diem[i] >= san), key=lambda i: (-diem[i], i))
    return (co + [i for i in range(len(uv)) if i not in diem])[:k], tt
