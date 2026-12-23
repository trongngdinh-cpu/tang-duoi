import asyncio

async def dieu_phoi(nhiem_vu, chia, tho, gop, max_tho=3, han=5.0, ngan_sach=100, lai=1):
    viec, cua, token = chia(nhiem_vu), asyncio.Semaphore(max_tho), 0

    async def mot(v):
        nonlocal token
        async with cua:
            for _ in range(lai + 1):
                if token >= ngan_sach:
                    return None
                try:
                    kq, n = await asyncio.wait_for(tho(v), han)
                except Exception:
                    continue
                token += n
                return kq
        return None

    kq = await asyncio.gather(*map(mot, viec))
    hong = sum(k is None for k in kq)
    return {"tra_loi": gop(nhiem_vu, list(zip(viec, kq))) if hong < len(viec) else None, "token": token, "hong": hong}
